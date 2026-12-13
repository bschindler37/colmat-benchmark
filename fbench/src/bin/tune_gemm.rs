//! Stage 1 tuning-harness measurement binary for `colmat` `f64` GEMM (`colmat-benchmark#152`).
//!
//! Measures `colmat::linalg::matmul::matmul` across declared forced-team-width candidates on
//! declared `(m, n, k, order, ld_pad)` cells, checking every candidate against a naive `f64`
//! reference product **before** priming or timing it. A candidate that fails correctness on a cell
//! is dropped from that cell and reported (never timed).
//!
//! Every timed sample is written as one JSONL record (`schema: "colmat-tune/1"`), carrying the
//! same core field names as `driver-bench/1` plus explicit per-operand strides and source
//! revisions.

#![allow(clippy::needless_range_loop)]

use colmat::{Accum, MatMut, MatRef, Par};
use std::fs::{File, OpenOptions};
use std::hint::black_box;
use std::io::{self, BufRead, BufReader, BufWriter, Write};
use std::path::PathBuf;
use std::process::ExitCode;
use std::time::{Duration, Instant};

const SCHEMA_SAMPLE: &str = "colmat-tune/1";
const SCHEMA_DROP: &str = "colmat-tune-drop/1";

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
enum Order {
    F,
    C,
}

impl Order {
    fn parse(text: &str) -> Result<Self, String> {
        match text.trim().to_ascii_lowercase().as_str() {
            "f" | "col" | "col-major" => Ok(Order::F),
            "c" | "row" | "row-major" => Ok(Order::C),
            other => Err(format!("invalid order {other:?}; expected 'f' or 'c'")),
        }
    }

    fn label(self) -> &'static str {
        match self {
            Order::F => "f",
            Order::C => "c",
        }
    }
}

#[derive(Clone, Debug, PartialEq, Eq)]
struct CellSpec {
    m: usize,
    n: usize,
    k: usize,
    order: Order,
    ld_pad: usize,
    group: String,
}

#[derive(Clone, Debug, PartialEq, Eq)]
struct CandidateSpec {
    name: String,
    width_effective: usize,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
struct MatrixLayout {
    rows: usize,
    cols: usize,
    row_stride: isize,
    col_stride: isize,
    len: usize,
}

impl MatrixLayout {
    fn new(rows: usize, cols: usize, order: Order, ld_pad: usize) -> Self {
        match order {
            Order::F => {
                let ld = rows + ld_pad;
                Self {
                    rows,
                    cols,
                    row_stride: 1,
                    col_stride: ld as isize,
                    len: ld * cols,
                }
            }
            Order::C => {
                let ld = cols + ld_pad;
                Self {
                    rows,
                    cols,
                    row_stride: ld as isize,
                    col_stride: 1,
                    len: rows * ld,
                }
            }
        }
    }

    #[inline]
    fn offset(self, i: usize, j: usize) -> usize {
        (i as isize * self.row_stride + j as isize * self.col_stride) as usize
    }
}

/// Deterministic case seed (same mixing constants as `fbench/src/shared.rs`).
fn case_seed(m: usize, n: usize, k: usize, salt: usize) -> u64 {
    (m as u64)
        .wrapping_mul(0x9E37_79B9)
        .wrapping_add((n as u64).wrapping_mul(0x85EB_CA6B))
        .wrapping_add((k as u64).wrapping_mul(0xC2B2_AE35))
        .wrapping_add((salt as u64).wrapping_mul(0x1656_67B1))
        .wrapping_add(0x5EED)
}

/// Deterministic `f64` matrix entries in `[-1, 1]` laid out with `layout`. Padding entries
/// (when `ld_pad > 0`) are filled with `0.0`.
fn fill_matrix(layout: MatrixLayout, seed: u64) -> Vec<f64> {
    let mut state = seed.wrapping_mul(0x9E37_79B9_7F4A_7C15) | 1;
    let mut next_u64 = || {
        state ^= state << 13;
        state ^= state >> 7;
        state ^= state << 17;
        state
    };
    let mut buf = vec![0.0_f64; layout.len];
    for j in 0..layout.cols {
        for i in 0..layout.rows {
            let unit = (next_u64() >> 11) as f64 / ((1u64 << 53) as f64);
            buf[layout.offset(i, j)] = 2.0 * unit - 1.0;
        }
    }
    buf
}

/// Provider-independent naive `f64` GEMM reference (`C = A * B`, `alpha = 1.0`).
/// Uses cache-friendly loop order per layout so reference computation stays fast outside timing.
fn reference_gemm(
    m: usize,
    n: usize,
    k: usize,
    a: &[f64],
    la: MatrixLayout,
    b: &[f64],
    lb: MatrixLayout,
    lc: MatrixLayout,
) -> Vec<f64> {
    let mut c = vec![0.0_f64; lc.len];
    if lc.row_stride == 1 {
        // Column-major: j-p-i sweeps contiguous columns of A and C.
        for j in 0..n {
            let c_col = (j as isize * lc.col_stride) as usize;
            for p in 0..k {
                let b_pj = b[lb.offset(p, j)];
                let a_col = (p as isize * la.col_stride) as usize;
                if la.row_stride == 1 {
                    for i in 0..m {
                        c[c_col + i] += a[a_col + i] * b_pj;
                    }
                } else {
                    for i in 0..m {
                        c[c_col + i] += a[la.offset(i, p)] * b_pj;
                    }
                }
            }
        }
    } else {
        // Row-major: i-p-j sweeps contiguous rows of B and C.
        for i in 0..m {
            let c_row = (i as isize * lc.row_stride) as usize;
            for p in 0..k {
                let a_ip = a[la.offset(i, p)];
                let b_row = (p as isize * lb.row_stride) as usize;
                if lb.col_stride == 1 {
                    for j in 0..n {
                        c[c_row + j] += a_ip * b[b_row + j];
                    }
                } else {
                    for j in 0..n {
                        c[c_row + j] += a_ip * b[lb.offset(p, j)];
                    }
                }
            }
        }
    }
    c
}

#[derive(Clone, Copy, Debug)]
struct CheckOutcome {
    passed: bool,
    max_diff: f64,
    scale: f64,
    residual: f64,
    tolerance: f64,
    non_finite: bool,
}

/// Compare candidate output `c` against `c_ref` over logical `(0..m, 0..n)` entries.
/// Fails if any entry is non-finite or `max|c - c_ref| > tol * max(m, n, k) * max(frob(c_ref), 1)`.
fn check_gemm(
    m: usize,
    n: usize,
    k: usize,
    c: &[f64],
    c_ref: &[f64],
    lc: MatrixLayout,
    tol: f64,
) -> CheckOutcome {
    let mut norm_sq = 0.0_f64;
    let mut max_diff = 0.0_f64;
    let mut non_finite = false;
    for j in 0..n {
        for i in 0..m {
            let idx = lc.offset(i, j);
            let got = c[idx];
            let want = c_ref[idx];
            if !got.is_finite() || !want.is_finite() {
                non_finite = true;
            } else {
                let d = (got - want).abs();
                if d > max_diff {
                    max_diff = d;
                }
                norm_sq += want * want;
            }
        }
    }
    let scale = norm_sq.sqrt().max(1.0);
    let dim = m.max(n).max(k).max(1) as f64;
    let tolerance = tol * dim;
    let residual = if non_finite {
        f64::INFINITY
    } else {
        max_diff / scale
    };
    let passed = !non_finite && residual <= tolerance;
    CheckOutcome {
        passed,
        max_diff,
        scale,
        residual,
        tolerance,
        non_finite,
    }
}

/// Run one `colmat::linalg::matmul::matmul` call using a borrowed `Par` token.
#[inline]
fn run_matmul_once(
    a: &[f64],
    la: MatrixLayout,
    b: &[f64],
    lb: MatrixLayout,
    c: &mut [f64],
    lc: MatrixLayout,
    par: Par<'_>,
) {
    // SAFETY: buffers were allocated with `layout.len` elements matching `(rows, cols, row_stride, col_stride)`.
    let lhs = unsafe {
        MatRef::from_raw_parts(a.as_ptr(), la.rows, la.cols, la.row_stride, la.col_stride)
    };
    let rhs = unsafe {
        MatRef::from_raw_parts(b.as_ptr(), lb.rows, lb.cols, lb.row_stride, lb.col_stride)
    };
    let dst = unsafe {
        MatMut::from_raw_parts_mut(c.as_mut_ptr(), lc.rows, lc.cols, lc.row_stride, lc.col_stride)
    };
    colmat::linalg::matmul::matmul(dst, Accum::Replace, lhs, rhs, 1.0_f64, par);
}

/// Execute `f` with a held team of `width_effective` threads (`Par::Seq` when `width_effective == 1`).
fn with_forced_width<R: Send>(
    width_effective: usize,
    f: impl Send + FnOnce(Par<'_>) -> R,
) -> Result<R, String> {
    if width_effective == 0 {
        return Err("width_effective must be >= 1".to_owned());
    }
    if width_effective == 1 {
        return Ok(f(Par::Seq));
    }
    #[cfg(feature = "fork-team")]
    {
        Ok(colmat::team::with_team(width_effective, f))
    }
    #[cfg(not(feature = "fork-team"))]
    {
        Err(format!(
            "cannot force team width {width_effective}: binary was built without feature 'fork-team'"
        ))
    }
}

/// Prime for `prime_ms` wall time, then time `matmul` calls under a held team until both
/// `min_samples` and `min_sample_ms` of clocked time have been collected (capped by `max_samples`).
/// Zeroing `c` happens outside every clocked region so stale output cannot carry over.
fn measure_candidate(
    a: &[f64],
    la: MatrixLayout,
    b: &[f64],
    lb: MatrixLayout,
    c: &mut [f64],
    lc: MatrixLayout,
    width_effective: usize,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
) -> Result<Vec<u64>, String> {
    let min_s = min_samples.max(1);
    let max_s = max_samples.max(min_s);
    let prime_dur = Duration::from_millis(prime_ms);
    let sample_budget = Duration::from_millis(min_sample_ms);

    with_forced_width(width_effective, |mut par| {
        if prime_ms > 0 {
            let until = Instant::now() + prime_dur;
            while Instant::now() < until {
                run_matmul_once(a, la, b, lb, c, lc, par.reborrow());
                black_box(c.as_ptr());
            }
        }
        let mut samples = Vec::with_capacity(min_s);
        let mut total = Duration::ZERO;
        while (total < sample_budget || samples.len() < min_s) && samples.len() < max_s {
            c.fill(0.0);
            let start = Instant::now();
            run_matmul_once(a, la, b, lb, c, lc, par.reborrow());
            let elapsed = start.elapsed();
            black_box(c.as_ptr());
            total += elapsed;
            samples.push(elapsed.as_nanos() as u64);
        }
        samples
    })
}

/// Detect the host's ISA feature string (aligned with `driver-bench/common.rs`).
fn detect_isa() -> String {
    #[allow(unused_mut)]
    let mut features: Vec<&str> = vec![std::env::consts::ARCH];
    #[cfg(target_arch = "x86_64")]
    {
        if std::is_x86_feature_detected!("avx512f") {
            features.push("avx512f");
        }
        if std::is_x86_feature_detected!("avx2") {
            features.push("avx2");
        }
        if std::is_x86_feature_detected!("fma") {
            features.push("fma");
        }
    }
    #[cfg(target_arch = "aarch64")]
    {
        features.push("neon");
    }
    features.join("+")
}

/// Read `Cpus_allowed_list` from `/proc/self/status` on Linux (empty string if unavailable).
fn read_observed_cpus() -> Option<String> {
    let status = std::fs::read_to_string("/proc/self/status").ok()?;
    for line in status.lines() {
        if let Some(rest) = line.strip_prefix("Cpus_allowed_list:") {
            return Some(rest.trim().to_owned());
        }
    }
    None
}

fn json_str(s: &str) -> String {
    let mut out = String::with_capacity(s.len() + 2);
    out.push('"');
    for ch in s.chars() {
        match ch {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
            c => out.push(c),
        }
    }
    out.push('"');
    out
}

fn json_f64(v: f64) -> String {
    if v.is_finite() {
        format!("{v:e}")
    } else {
        "null".to_owned()
    }
}

fn json_opt_str(v: Option<&str>) -> String {
    match v {
        Some(s) => json_str(s),
        None => "null".to_owned(),
    }
}

struct EmitContext<'a> {
    isa: &'a str,
    toolchain: &'a str,
    colmat_rev: &'a str,
    colmat_dirty: bool,
    harness_rev: &'a str,
    harness_dirty: bool,
    binary_sha256: Option<&'a str>,
    width_requested: usize,
    rep: usize,
}

fn format_sample_record(
    cell: &CellSpec,
    la: MatrixLayout,
    lb: MatrixLayout,
    lc: MatrixLayout,
    cand: &CandidateSpec,
    residual: f64,
    ctx: &EmitContext<'_>,
    sample_idx: usize,
    ns: u64,
) -> String {
    format!(
        concat!(
            "{{\"schema\":{},\"primitive\":\"gemm\",\"dtype\":\"f64\",",
            "\"m\":{},\"n\":{},\"k\":{},\"shape_group\":{},",
            "\"row_stride\":{},\"col_stride\":{},",
            "\"strides\":{{\"a\":[{},{}],\"b\":[{},{}],\"c\":[{},{}]}},",
            "\"flags\":{{\"order\":{},\"accum\":\"replace\",\"conj_lhs\":\"no\",\"conj_rhs\":\"no\",\"alpha\":1.0,\"ld_pad\":{}}},",
            "\"candidate\":{},\"width_requested\":{},\"width_effective\":{},",
            "\"isa\":{},\"toolchain\":{},\"binary_sha256\":{},",
            "\"revisions\":{{\"colmat\":{},\"colmat_dirty\":{},\"harness\":{},\"harness_dirty\":{}}},",
            "\"scratch_bytes\":null,\"residual\":{},\"rep\":{},\"sample\":{},\"ns\":{}}}"
        ),
        json_str(SCHEMA_SAMPLE),
        cell.m,
        cell.n,
        cell.k,
        json_str(&cell.group),
        lc.row_stride,
        lc.col_stride,
        la.row_stride,
        la.col_stride,
        lb.row_stride,
        lb.col_stride,
        lc.row_stride,
        lc.col_stride,
        json_str(cell.order.label()),
        cell.ld_pad,
        json_str(&cand.name),
        ctx.width_requested,
        cand.width_effective,
        json_str(ctx.isa),
        json_str(ctx.toolchain),
        json_opt_str(ctx.binary_sha256),
        json_str(ctx.colmat_rev),
        ctx.colmat_dirty,
        json_str(ctx.harness_rev),
        ctx.harness_dirty,
        json_f64(residual),
        ctx.rep,
        sample_idx,
        ns,
    )
}

fn format_drop_record(
    cell: &CellSpec,
    la: MatrixLayout,
    lb: MatrixLayout,
    lc: MatrixLayout,
    cand: &CandidateSpec,
    outcome: CheckOutcome,
    ctx: &EmitContext<'_>,
    reason: &str,
) -> String {
    format!(
        concat!(
            "{{\"schema\":{},\"primitive\":\"gemm\",\"dtype\":\"f64\",",
            "\"m\":{},\"n\":{},\"k\":{},\"shape_group\":{},",
            "\"strides\":{{\"a\":[{},{}],\"b\":[{},{}],\"c\":[{},{}]}},",
            "\"flags\":{{\"order\":{},\"accum\":\"replace\",\"conj_lhs\":\"no\",\"conj_rhs\":\"no\",\"alpha\":1.0,\"ld_pad\":{}}},",
            "\"candidate\":{},\"width_requested\":{},\"width_effective\":{},",
            "\"isa\":{},\"toolchain\":{},\"binary_sha256\":{},",
            "\"revisions\":{{\"colmat\":{},\"colmat_dirty\":{},\"harness\":{},\"harness_dirty\":{}}},",
            "\"rep\":{},\"residual\":{},\"tolerance\":{},\"non_finite\":{},\"reason\":{}}}"
        ),
        json_str(SCHEMA_DROP),
        cell.m,
        cell.n,
        cell.k,
        json_str(&cell.group),
        la.row_stride,
        la.col_stride,
        lb.row_stride,
        lb.col_stride,
        lc.row_stride,
        lc.col_stride,
        json_str(cell.order.label()),
        cell.ld_pad,
        json_str(&cand.name),
        ctx.width_requested,
        cand.width_effective,
        json_str(ctx.isa),
        json_str(ctx.toolchain),
        json_opt_str(ctx.binary_sha256),
        json_str(ctx.colmat_rev),
        ctx.colmat_dirty,
        json_str(ctx.harness_rev),
        ctx.harness_dirty,
        ctx.rep,
        json_f64(outcome.residual),
        json_f64(outcome.tolerance),
        outcome.non_finite,
        json_str(reason),
    )
}

fn parse_cell_spec(text: &str) -> Result<CellSpec, String> {
    let sep = if text.contains('\t') { '\t' } else { ',' };
    let parts: Vec<&str> = text.split(sep).map(str::trim).collect();
    if parts.len() < 4 || parts.len() > 6 {
        return Err(format!(
            "invalid cell spec {text:?}; expected m,n,k,order[,ld_pad[,group]]"
        ));
    }
    let m: usize = parts[0]
        .parse()
        .map_err(|_| format!("invalid m in cell {text:?}"))?;
    let n: usize = parts[1]
        .parse()
        .map_err(|_| format!("invalid n in cell {text:?}"))?;
    let k: usize = parts[2]
        .parse()
        .map_err(|_| format!("invalid k in cell {text:?}"))?;
    if m == 0 || n == 0 || k == 0 {
        return Err(format!("cell dimensions must be positive: {text:?}"));
    }
    let order = Order::parse(parts[3])?;
    let ld_pad: usize = if parts.len() >= 5 && !parts[4].is_empty() {
        parts[4]
            .parse()
            .map_err(|_| format!("invalid ld_pad in cell {text:?}"))?
    } else {
        0
    };
    let group = if parts.len() >= 6 {
        parts[5].to_owned()
    } else {
        String::new()
    };
    Ok(CellSpec {
        m,
        n,
        k,
        order,
        ld_pad,
        group,
    })
}

fn parse_candidates(text: &str) -> Result<Vec<CandidateSpec>, String> {
    let mut out = Vec::new();
    for item in text.split(',').map(str::trim).filter(|s| !s.is_empty()) {
        let (name, w) = item
            .split_once(':')
            .ok_or_else(|| format!("invalid candidate {item:?}; expected name:width"))?;
        let width_effective: usize = w
            .trim()
            .parse()
            .map_err(|_| format!("invalid width in candidate {item:?}"))?;
        if width_effective == 0 {
            return Err(format!("candidate {name:?} width must be >= 1"));
        }
        out.push(CandidateSpec {
            name: name.trim().to_owned(),
            width_effective,
        });
    }
    if out.is_empty() {
        return Err("at least one candidate is required".to_owned());
    }
    Ok(out)
}

fn load_cells_file(path: &PathBuf) -> Result<Vec<CellSpec>, String> {
    let file =
        File::open(path).map_err(|e| format!("cannot open cells file {}: {e}", path.display()))?;
    let mut out = Vec::new();
    for (lineno, line) in BufReader::new(file).lines().enumerate() {
        let line = line.map_err(|e| format!("read error in {}: {e}", path.display()))?;
        let trimmed = line.trim();
        if trimmed.is_empty() || trimmed.starts_with('#') {
            continue;
        }
        let cell = parse_cell_spec(trimmed)
            .map_err(|e| format!("{}:{}: {e}", path.display(), lineno + 1))?;
        out.push(cell);
    }
    Ok(out)
}

struct SweepArgs {
    cells: Vec<CellSpec>,
    candidates: Vec<CandidateSpec>,
    width_requested: usize,
    rep: usize,
    prime_ms: u64,
    min_samples: usize,
    min_sample_ms: u64,
    max_samples: usize,
    tol: f64,
    colmat_rev: String,
    colmat_dirty: bool,
    harness_rev: String,
    harness_dirty: bool,
    toolchain: String,
    binary_sha256: Option<String>,
    out_path: Option<PathBuf>,
    dropped_out_path: Option<PathBuf>,
    affinity_out_path: Option<PathBuf>,
}

fn parse_bool(text: &str, flag: &str) -> Result<bool, String> {
    match text.trim().to_ascii_lowercase().as_str() {
        "true" | "1" | "yes" => Ok(true),
        "false" | "0" | "no" => Ok(false),
        other => Err(format!("invalid boolean {other:?} for {flag}")),
    }
}

fn parse_sweep_args(args: &[String]) -> Result<SweepArgs, String> {
    let mut cells = Vec::new();
    let mut candidates: Option<Vec<CandidateSpec>> = None;
    let mut width_requested: usize = 1;
    let mut rep: usize = 0;
    let mut prime_ms: u64 = 250;
    let mut min_samples: usize = 11;
    let mut min_sample_ms: u64 = 50;
    let mut max_samples: usize = 201;
    let mut tol: f64 = 1e-10;
    let mut colmat_rev = "unknown".to_owned();
    let mut colmat_dirty = false;
    let mut harness_rev = "unknown".to_owned();
    let mut harness_dirty = false;
    let mut toolchain = "unknown".to_owned();
    let mut binary_sha256: Option<String> = None;
    let mut out_path: Option<PathBuf> = None;
    let mut dropped_out_path: Option<PathBuf> = None;
    let mut affinity_out_path: Option<PathBuf> = None;
    let mut allow_oversubscribe = false;

    let mut i = 0;
    while i < args.len() {
        let flag = args[i].as_str();
        let next = |i: &mut usize, name: &str| -> Result<String, String> {
            *i += 1;
            args.get(*i)
                .cloned()
                .ok_or_else(|| format!("{name} requires a value"))
        };
        match flag {
            "--cell" => cells.push(parse_cell_spec(&next(&mut i, flag)?)?),
            "--cells-file" => {
                let p = PathBuf::from(next(&mut i, flag)?);
                cells.extend(load_cells_file(&p)?);
            }
            "--candidates" => candidates = Some(parse_candidates(&next(&mut i, flag)?)?),
            "--width-requested" => {
                let v = next(&mut i, flag)?;
                width_requested = v
                    .parse()
                    .map_err(|_| format!("invalid --width-requested {v:?}"))?;
            }
            "--rep" => {
                let v = next(&mut i, flag)?;
                rep = v.parse().map_err(|_| format!("invalid --rep {v:?}"))?;
            }
            "--prime-ms" => {
                let v = next(&mut i, flag)?;
                prime_ms = v.parse().map_err(|_| format!("invalid --prime-ms {v:?}"))?;
            }
            "--samples" => {
                let v = next(&mut i, flag)?;
                min_samples = v.parse().map_err(|_| format!("invalid --samples {v:?}"))?;
            }
            "--min-sample-ms" => {
                let v = next(&mut i, flag)?;
                min_sample_ms = v
                    .parse()
                    .map_err(|_| format!("invalid --min-sample-ms {v:?}"))?;
            }
            "--max-samples" => {
                let v = next(&mut i, flag)?;
                max_samples = v
                    .parse()
                    .map_err(|_| format!("invalid --max-samples {v:?}"))?;
            }
            "--tol" => {
                let v = next(&mut i, flag)?;
                tol = v.parse().map_err(|_| format!("invalid --tol {v:?}"))?;
            }
            "--colmat-rev" => colmat_rev = next(&mut i, flag)?,
            "--colmat-dirty" => colmat_dirty = parse_bool(&next(&mut i, flag)?, flag)?,
            "--harness-rev" => harness_rev = next(&mut i, flag)?,
            "--harness-dirty" => harness_dirty = parse_bool(&next(&mut i, flag)?, flag)?,
            "--toolchain" => toolchain = next(&mut i, flag)?,
            "--binary-sha256" => binary_sha256 = Some(next(&mut i, flag)?),
            "--out" => {
                let v = next(&mut i, flag)?;
                out_path = if v == "-" { None } else { Some(PathBuf::from(v)) };
            }
            "--dropped-out" => dropped_out_path = Some(PathBuf::from(next(&mut i, flag)?)),
            "--affinity-out" => affinity_out_path = Some(PathBuf::from(next(&mut i, flag)?)),
            "--allow-oversubscribe" => allow_oversubscribe = true,
            other => return Err(format!("unknown argument {other:?}")),
        }
        i += 1;
    }

    if width_requested == 0 {
        return Err("--width-requested must be >= 1".to_owned());
    }
    if cells.is_empty() {
        return Err("at least one --cell or --cells-file entry is required".to_owned());
    }
    let candidates =
        candidates.ok_or_else(|| "--candidates name:width,... is required".to_owned())?;
    if !allow_oversubscribe {
        for c in &candidates {
            if c.width_effective > width_requested {
                return Err(format!(
                    "candidate {:?} requests width_effective={} > width_requested={} (refusing to oversubscribe)",
                    c.name, c.width_effective, width_requested
                ));
            }
        }
    }

    Ok(SweepArgs {
        cells,
        candidates,
        width_requested,
        rep,
        prime_ms,
        min_samples,
        min_sample_ms,
        max_samples,
        tol,
        colmat_rev,
        colmat_dirty,
        harness_rev,
        harness_dirty,
        toolchain,
        binary_sha256,
        out_path,
        dropped_out_path,
        affinity_out_path,
    })
}

fn write_affinity_sidecar(path: &PathBuf, width_requested: usize) -> Result<(), String> {
    let observed = read_observed_cpus().unwrap_or_else(|| "unavailable".to_owned());
    let placement = std::env::var("FBENCH_PLACEMENT").unwrap_or_else(|_| "unknown".to_owned());
    let content = format!(
        "observed_cpus: {observed}\nwidth_requested: {width_requested}\nplacement: {placement}\nsource: Cpus_allowed_list of /proc/self/status in tune_gemm\n"
    );
    std::fs::write(path, content)
        .map_err(|e| format!("cannot write affinity sidecar {}: {e}", path.display()))
}

/// Evaluate and time all candidates for a single cell.
///
/// Invariant: for each candidate, the correctness check (`eval_once` + `check_gemm` against the
/// naive `f64` reference) MUST run before `measure`. A candidate that fails the correctness gate
/// is recorded as a `colmat-tune-drop/1` event and skipped via `continue`, so a rejected candidate
/// is never primed or measured.
fn run_cell_candidates<FEval, FMeasure>(
    cell: &CellSpec,
    candidates: &[CandidateSpec],
    tol: f64,
    ctx: &EmitContext<'_>,
    sample_writer: &mut dyn Write,
    mut drop_writer: Option<&mut dyn Write>,
    mut eval_once: FEval,
    mut measure: FMeasure,
) -> Result<(), String>
where
    FEval: FnMut(
        &[f64],
        MatrixLayout,
        &[f64],
        MatrixLayout,
        &mut [f64],
        MatrixLayout,
        &CandidateSpec,
    ) -> Result<(), String>,
    FMeasure: FnMut(
        &[f64],
        MatrixLayout,
        &[f64],
        MatrixLayout,
        &mut [f64],
        MatrixLayout,
        &CandidateSpec,
    ) -> Result<Vec<u64>, String>,
{
    let la = MatrixLayout::new(cell.m, cell.k, cell.order, cell.ld_pad);
    let lb = MatrixLayout::new(cell.k, cell.n, cell.order, cell.ld_pad);
    let lc = MatrixLayout::new(cell.m, cell.n, cell.order, cell.ld_pad);

    let a = fill_matrix(la, case_seed(cell.m, cell.k, cell.n, 1));
    let b = fill_matrix(lb, case_seed(cell.k, cell.n, cell.m, 2));
    let c_ref = reference_gemm(cell.m, cell.n, cell.k, &a, la, &b, lb, lc);
    let mut c = vec![0.0_f64; lc.len];

    for cand in candidates {
        // Correctness BEFORE timing: run once with the candidate's forced width and check
        // against `c_ref`. A failing candidate is dropped from this cell and never timed.
        c.fill(0.0);
        eval_once(&a, la, &b, lb, &mut c, lc, cand)?;
        let outcome = check_gemm(cell.m, cell.n, cell.k, &c, &c_ref, lc, tol);
        if !outcome.passed {
            let reason = if outcome.non_finite {
                "non-finite entry in candidate GEMM output".to_owned()
            } else {
                format!(
                    "residual {:e} (max_diff {:e}, scale {:e}) exceeds tolerance {:e}",
                    outcome.residual, outcome.max_diff, outcome.scale, outcome.tolerance
                )
            };
            eprintln!(
                "tune_gemm: DROPPED candidate={} cell={}x{}x{} order={} ld_pad={} width_req={} width_eff={} rep={}: {}",
                cand.name,
                cell.m,
                cell.n,
                cell.k,
                cell.order.label(),
                cell.ld_pad,
                ctx.width_requested,
                cand.width_effective,
                ctx.rep,
                reason
            );
            let line = format_drop_record(cell, la, lb, lc, cand, outcome, ctx, &reason);
            if let Some(ref mut dw) = drop_writer {
                writeln!(dw, "{line}")
                    .map_err(|e| format!("failed writing drop record: {e}"))?;
                dw.flush()
                    .map_err(|e| format!("failed flushing drop record: {e}"))?;
            }
            continue;
        }

        let samples = measure(&a, la, &b, lb, &mut c, lc, cand)?;

        for (idx, ns) in samples.iter().enumerate() {
            let line = format_sample_record(
                cell,
                la,
                lb,
                lc,
                cand,
                outcome.residual,
                ctx,
                idx,
                *ns,
            );
            writeln!(sample_writer, "{line}")
                .map_err(|e| format!("failed writing sample record: {e}"))?;
        }
        sample_writer
            .flush()
            .map_err(|e| format!("failed flushing sample output: {e}"))?;
    }

    Ok(())
}

fn run_sweep(args: SweepArgs) -> Result<(), String> {
    if let Some(ref aff) = args.affinity_out_path {
        write_affinity_sidecar(aff, args.width_requested)?;
    }

    let isa = detect_isa();
    let ctx = EmitContext {
        isa: &isa,
        toolchain: &args.toolchain,
        colmat_rev: &args.colmat_rev,
        colmat_dirty: args.colmat_dirty,
        harness_rev: &args.harness_rev,
        harness_dirty: args.harness_dirty,
        binary_sha256: args.binary_sha256.as_deref(),
        width_requested: args.width_requested,
        rep: args.rep,
    };

    let mut sample_writer: Box<dyn Write> = match &args.out_path {
        Some(path) => {
            let f = OpenOptions::new()
                .create(true)
                .append(true)
                .open(path)
                .map_err(|e| format!("cannot open output {}: {e}", path.display()))?;
            Box::new(BufWriter::new(f))
        }
        None => Box::new(BufWriter::new(io::stdout().lock())),
    };

    let mut drop_writer: Option<BufWriter<File>> = match &args.dropped_out_path {
        Some(path) => {
            let f = OpenOptions::new()
                .create(true)
                .append(true)
                .open(path)
                .map_err(|e| format!("cannot open dropped output {}: {e}", path.display()))?;
            Some(BufWriter::new(f))
        }
        None => None,
    };

    for cell in &args.cells {
        let dw: Option<&mut dyn Write> = match drop_writer.as_mut() {
            Some(w) => Some(w),
            None => None,
        };
        run_cell_candidates(
            cell,
            &args.candidates,
            args.tol,
            &ctx,
            sample_writer.as_mut(),
            dw,
            |a, la, b, lb, c, lc, cand| {
                with_forced_width(cand.width_effective, |par| {
                    run_matmul_once(a, la, b, lb, c, lc, par);
                })
            },
            |a, la, b, lb, c, lc, cand| {
                measure_candidate(
                    a,
                    la,
                    b,
                    lb,
                    c,
                    lc,
                    cand.width_effective,
                    args.prime_ms,
                    args.min_samples,
                    args.min_sample_ms,
                    args.max_samples,
                )
            },
        )?;
    }

    Ok(())
}

fn run_info() {
    println!("schema={SCHEMA_SAMPLE}");
    println!("isa={}", detect_isa());
    println!(
        "observed_cpus={}",
        read_observed_cpus().unwrap_or_else(|| "unavailable".to_owned())
    );
    println!(
        "placement={}",
        std::env::var("FBENCH_PLACEMENT").unwrap_or_else(|_| "unknown".to_owned())
    );
    println!("fork_team={}", cfg!(feature = "fork-team"));
}

fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    match args.first().map(String::as_str) {
        Some("info") => {
            run_info();
            ExitCode::SUCCESS
        }
        Some("sweep") => match parse_sweep_args(&args[1..]).and_then(run_sweep) {
            Ok(()) => ExitCode::SUCCESS,
            Err(err) => {
                eprintln!("tune_gemm: error: {err}");
                ExitCode::from(2)
            }
        },
        _ => {
            eprintln!(
                "usage: tune_gemm info | sweep --width-requested W --candidates name:w,... (--cell m,n,k,order[,ld_pad[,group]] | --cells-file PATH) [--rep R] [--prime-ms MS] [--samples N] [--min-sample-ms MS] [--max-samples N] [--tol F] [--out PATH] [--dropped-out PATH] [--affinity-out PATH]"
            );
            ExitCode::from(2)
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn layouts_and_strides_cover_f_c_and_padding() {
        let lf = MatrixLayout::new(4, 3, Order::F, 0);
        assert_eq!((lf.row_stride, lf.col_stride, lf.len), (1, 4, 12));
        assert_eq!(lf.offset(3, 2), 11);

        let lf_pad = MatrixLayout::new(4, 3, Order::F, 2);
        assert_eq!((lf_pad.row_stride, lf_pad.col_stride, lf_pad.len), (1, 6, 18));
        assert_eq!(lf_pad.offset(3, 2), 15);

        let lc = MatrixLayout::new(4, 3, Order::C, 0);
        assert_eq!((lc.row_stride, lc.col_stride, lc.len), (3, 1, 12));
        assert_eq!(lc.offset(3, 2), 11);

        let lc_pad = MatrixLayout::new(4, 3, Order::C, 5);
        assert_eq!((lc_pad.row_stride, lc_pad.col_stride, lc_pad.len), (8, 1, 32));
        assert_eq!(lc_pad.offset(3, 2), 26);
    }

    #[test]
    fn colmat_matmul_matches_reference_across_orders_widths_and_padding() {
        let cases = [
            (16, 16, 16, Order::F, 0),
            (16, 16, 16, Order::C, 0),
            (8, 32, 24, Order::F, 3),
            (24, 8, 32, Order::C, 5),
        ];
        for (m, n, k, order, ld_pad) in cases {
            let la = MatrixLayout::new(m, k, order, ld_pad);
            let lb = MatrixLayout::new(k, n, order, ld_pad);
            let lc = MatrixLayout::new(m, n, order, ld_pad);
            let a = fill_matrix(la, case_seed(m, k, n, 1));
            let b = fill_matrix(lb, case_seed(k, n, m, 2));
            let c_ref = reference_gemm(m, n, k, &a, la, &b, lb, lc);
            for width in [1usize, 2usize] {
                let mut c = vec![0.0_f64; lc.len];
                with_forced_width(width, |par| {
                    run_matmul_once(&a, la, &b, lb, &mut c, lc, par);
                })
                .unwrap();
                let outcome = check_gemm(m, n, k, &c, &c_ref, lc, 1e-10);
                assert!(
                    outcome.passed,
                    "failed for {m}x{n}x{k} order={:?} pad={ld_pad} width={width}: residual={:e} tol={:e}",
                    order, outcome.residual, outcome.tolerance
                );
            }
        }
    }

    #[test]
    fn correctness_check_rejects_corrupted_and_nan_outputs() {
        let lc = MatrixLayout::new(4, 4, Order::F, 0);
        let c_ref = vec![1.0_f64; lc.len];
        let mut bad = c_ref.clone();
        bad[lc.offset(2, 1)] += 1e-3;
        let out = check_gemm(4, 4, 4, &bad, &c_ref, lc, 1e-10);
        assert!(!out.passed);
        assert!(!out.non_finite);

        let mut nan_out = c_ref.clone();
        nan_out[lc.offset(0, 0)] = f64::NAN;
        let out_nan = check_gemm(4, 4, 4, &nan_out, &c_ref, lc, 1e-10);
        assert!(!out_nan.passed);
        assert!(out_nan.non_finite);
    }

    #[test]
    fn oversubscribed_candidate_is_refused() {
        let args: Vec<String> = [
            "--width-requested",
            "2",
            "--candidates",
            "team-1:1,team-4:4",
            "--cell",
            "32,32,32,f,0,square",
        ]
        .into_iter()
        .map(String::from)
        .collect();
        let err = parse_sweep_args(&args).err().unwrap();
        assert!(err.contains("oversubscribe"), "{err}");
    }

    #[test]
    fn sample_record_carries_required_schema_fields() {
        let cell = CellSpec {
            m: 32,
            n: 32,
            k: 32,
            order: Order::F,
            ld_pad: 0,
            group: "square-small".to_owned(),
        };
        let la = MatrixLayout::new(32, 32, Order::F, 0);
        let lb = MatrixLayout::new(32, 32, Order::F, 0);
        let lc = MatrixLayout::new(32, 32, Order::F, 0);
        let cand = CandidateSpec {
            name: "team-4".to_owned(),
            width_effective: 4,
        };
        let sha = "a".repeat(64);
        let ctx = EmitContext {
            isa: "x86_64+avx2+fma",
            toolchain: "rustc 1.100.0",
            colmat_rev: "81560db94498478e8dd65153739e208391e434b6",
            colmat_dirty: false,
            harness_rev: "0c73cfb3f77e0000000000000000000000000000",
            harness_dirty: false,
            binary_sha256: Some(&sha),
            width_requested: 8,
            rep: 2,
        };
        let line = format_sample_record(&cell, la, lb, lc, &cand, 1.2e-15, &ctx, 3, 12345);
        for needle in [
            "\"schema\":\"colmat-tune/1\"",
            "\"primitive\":\"gemm\"",
            "\"dtype\":\"f64\"",
            "\"m\":32,\"n\":32,\"k\":32",
            "\"strides\":{\"a\":[1,32],\"b\":[1,32],\"c\":[1,32]}",
            "\"candidate\":\"team-4\"",
            "\"width_requested\":8,\"width_effective\":4",
            &format!("\"binary_sha256\":\"{sha}\""),
            "\"scratch_bytes\":null",
            "\"rep\":2,\"sample\":3,\"ns\":12345",
        ] {
            assert!(line.contains(needle), "missing {needle} in {line}");
        }
    }

    #[test]
    fn correctness_gate_runs_before_timing_and_drops_bad_candidate_without_measuring() {
        let cell = CellSpec {
            m: 8,
            n: 8,
            k: 8,
            order: Order::F,
            ld_pad: 0,
            group: "square-small".to_owned(),
        };
        let candidates = vec![
            CandidateSpec {
                name: "bad-stub".to_owned(),
                width_effective: 1,
            },
            CandidateSpec {
                name: "good-stub".to_owned(),
                width_effective: 1,
            },
        ];
        let sha = "b".repeat(64);
        let ctx = EmitContext {
            isa: "x86_64+avx2+fma",
            toolchain: "rustc 1.100.0",
            colmat_rev: "81560db94498478e8dd65153739e208391e434b6",
            colmat_dirty: false,
            harness_rev: "0c73cfb3f77e0000000000000000000000000000",
            harness_dirty: false,
            binary_sha256: Some(&sha),
            width_requested: 2,
            rep: 0,
        };

        let mut samples_buf: Vec<u8> = Vec::new();
        let mut drops_buf: Vec<u8> = Vec::new();
        let events = std::cell::RefCell::new(Vec::<String>::new());

        run_cell_candidates(
            &cell,
            &candidates,
            1e-10,
            &ctx,
            &mut samples_buf,
            Some(&mut drops_buf),
            |a, la, b, lb, c, lc, cand| {
                events.borrow_mut().push(format!("check:{}", cand.name));
                if cand.name == "bad-stub" {
                    // Return garbage output so the reference check rejects this candidate.
                    c.fill(999.0);
                } else {
                    with_forced_width(cand.width_effective, |par| {
                        run_matmul_once(a, la, b, lb, c, lc, par);
                    })?;
                }
                Ok(())
            },
            |_a, _la, _b, _lb, _c, _lc, cand| {
                events.borrow_mut().push(format!("measure:{}", cand.name));
                Ok(vec![1000, 1050])
            },
        )
        .unwrap();

        // Ordering check: bad-stub is checked and NEVER measured; good-stub is checked BEFORE measured.
        assert_eq!(
            *events.borrow(),
            vec![
                "check:bad-stub".to_owned(),
                "check:good-stub".to_owned(),
                "measure:good-stub".to_owned(),
            ]
        );

        let sample_lines: Vec<String> = String::from_utf8(samples_buf)
            .unwrap()
            .lines()
            .map(String::from)
            .collect();
        let drop_lines: Vec<String> = String::from_utf8(drops_buf)
            .unwrap()
            .lines()
            .map(String::from)
            .collect();

        // Zero sample records and exactly one drop record for bad-stub.
        assert_eq!(
            sample_lines.iter().filter(|l| l.contains("\"candidate\":\"bad-stub\"")).count(),
            0,
            "rejected candidate must yield zero sample records: {sample_lines:?}"
        );
        assert_eq!(drop_lines.len(), 1, "expected 1 drop record: {drop_lines:?}");
        assert!(drop_lines[0].contains("\"schema\":\"colmat-tune-drop/1\""));
        assert!(drop_lines[0].contains("\"candidate\":\"bad-stub\""));
        assert!(drop_lines[0].contains("\"isa\":\"x86_64+avx2+fma\""));
        assert!(drop_lines[0].contains(&format!("\"binary_sha256\":\"{sha}\"")));

        // Passing candidate yields its two sample records and no drop record.
        assert_eq!(
            sample_lines.iter().filter(|l| l.contains("\"candidate\":\"good-stub\"")).count(),
            2,
            "passing candidate must yield 2 sample records: {sample_lines:?}"
        );
    }
}
