// Shared by the two driver-bench binaries (`include!`d by `colmat-next/src/main.rs` and
// `colmat-rs/src/main.rs`): the inputs, the residual checks, the timing loop and the JSONL
// record. Both binaries build the same matrices from the same hash, so the two libraries
// factor the same input.

use std::io::Write as _;
use std::time::{Duration, Instant};

/// A value in [-1, 1] hashed from (i, j, salt).
fn h(i: usize, j: usize, salt: u64) -> f64 {
	let mut x = (i as u64).wrapping_mul(0x9e37_79b9_7f4a_7c15)
		^ (j as u64).wrapping_mul(0xc2b2_ae3d_27d4_eb4f)
		^ salt.wrapping_mul(0x1656_67b1_9e37_79f9);
	x ^= x >> 29;
	x = x.wrapping_mul(0xbf58_476d_1ce4_e5b9);
	x ^= x >> 32;
	((x % 2001) as f64 - 1000.0) / 1000.0
}

/// A complex value as (re, im); a real type ignores `im`.
type C = (f64, f64);

/// LU input: hashed entries in [-1, 1].
fn lu_value(i: usize, j: usize) -> C {
	(h(i, j, 1), h(i, j, 2))
}

/// Cholesky input: Hermitian and diagonally dominant (diagonal `n + 1`).
fn llt_value(i: usize, j: usize, n: usize) -> C {
	if i == j {
		(n as f64 + 1.0, 0.0)
	} else if i > j {
		(h(i, j, 3), h(i, j, 4))
	} else {
		(h(j, i, 3), -h(j, i, 4))
	}
}

fn cadd(a: C, b: C) -> C {
	(a.0 + b.0, a.1 + b.1)
}
fn cmul(a: C, b: C) -> C {
	(a.0 * b.0 - a.1 * b.1, a.0 * b.1 + a.1 * b.0)
}
fn conj(a: C) -> C {
	(a.0, -a.1)
}
fn abs(a: C) -> f64 {
	a.0.hypot(a.1)
}

/// The check vector of the residuals.
fn check_x(n: usize, complex: bool) -> Vec<C> {
	(0..n)
		.map(|i| (h(i, 0, 5), if complex { h(i, 0, 6) } else { 0.0 }))
		.collect()
}

/// `‖v‖∞ / (n · ‖A‖∞ · ‖x‖∞ · ε)` for the difference vector `v` of a factorization of the
/// `n x n` `a`. An O(n²) check with one vector: it catches a wrong factor or permutation, not a
/// rounding difference.
fn scaled(v: &[C], n: usize, a: &dyn Fn(usize, usize) -> C, x: &[C], eps: f64) -> f64 {
	let norm_a = (0..n)
		.map(|i| (0..n).map(|j| abs(a(i, j))).sum::<f64>())
		.fold(0.0, f64::max);
	let norm_x = x.iter().map(|&v| abs(v)).fold(0.0, f64::max);
	let norm_v = v.iter().map(|&v| abs(v)).fold(0.0, f64::max);
	norm_v / (n.max(1) as f64 * norm_a * norm_x * eps)
}

/// The residual of `P·A = L·U`: `(P·A)[i, :] = A[perm[i], :]`, `L` unit lower and `U` upper,
/// both read from the factored matrix `f`.
fn lu_residual(
	n: usize,
	a: &dyn Fn(usize, usize) -> C,
	f: &dyn Fn(usize, usize) -> C,
	perm: &[usize],
	complex: bool,
	eps: f64,
) -> f64 {
	let x = check_x(n, complex);
	// y = U·x
	let y: Vec<C> = (0..n)
		.map(|i| (i..n).fold((0.0, 0.0), |s, j| cadd(s, cmul(f(i, j), x[j]))))
		.collect();
	let v: Vec<C> = (0..n)
		.map(|i| {
			let ly = (0..i).fold(y[i], |s, j| cadd(s, cmul(f(i, j), y[j])));
			let pa = (0..n).fold((0.0, 0.0), |s, j| cadd(s, cmul(a(perm[i], j), x[j])));
			(pa.0 - ly.0, pa.1 - ly.1)
		})
		.collect();
	scaled(&v, n, a, &x, eps)
}

/// The residual of `A = L·Lᴴ`, `L` read from the lower triangle of the factored matrix `f`.
fn llt_residual(
	n: usize,
	a: &dyn Fn(usize, usize) -> C,
	f: &dyn Fn(usize, usize) -> C,
	complex: bool,
	eps: f64,
) -> f64 {
	let x = check_x(n, complex);
	// y = Lᴴ·x
	let y: Vec<C> = (0..n)
		.map(|i| (i..n).fold((0.0, 0.0), |s, j| cadd(s, cmul(conj(f(j, i)), x[j]))))
		.collect();
	let v: Vec<C> = (0..n)
		.map(|i| {
			let ly = (0..=i).fold((0.0, 0.0), |s, j| cadd(s, cmul(f(i, j), y[j])));
			let ax = (0..n).fold((0.0, 0.0), |s, j| cadd(s, cmul(a(i, j), x[j])));
			(ax.0 - ly.0, ax.1 - ly.1)
		})
		.collect();
	scaled(&v, n, a, &x, eps)
}

/// A residual above this many `n · ‖A‖ · ‖x‖ · ε` fails the cell before it is timed.
const RESIDUAL_LIMIT: f64 = 100.0;

const ALL_SIZES: &[usize] = &[
	16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024, 1536, 2048, 3072, 4096,
];

fn env_or<T: std::str::FromStr>(name: &str, default: T) -> T {
	match std::env::var(name) {
		Ok(v) => v
			.parse()
			.unwrap_or_else(|_| panic!("{name}={v} does not parse")),
		Err(_) => default,
	}
}

/// `BENCH_SIZES=64,128` restricts the sizes.
fn sizes() -> Vec<usize> {
	match std::env::var("BENCH_SIZES") {
		Ok(v) => v.split(',').map(|x| x.trim().parse().unwrap()).collect(),
		Err(_) => ALL_SIZES.to_vec(),
	}
}

/// Spins for `BENCH_PRIME_MS` (default 1000) of wall time: the same priming before every cell,
/// whatever its size (the shared benchmark rules: "prime, then time").
fn prime() {
	let until = Instant::now() + Duration::from_millis(env_or("BENCH_PRIME_MS", 1000));
	let mut x = 0u64;
	while Instant::now() < until {
		for _ in 0..1000 {
			x = std::hint::black_box(x.wrapping_mul(6364136223846793005).wrapping_add(1));
		}
	}
}

/// Times `f` (which returns the time of one timed call, the input restored outside it): after
/// [`prime`], samples until `BENCH_MS` (default 400) of timed calls and at least
/// `BENCH_MIN_SAMPLES` (default 11) samples, at most `BENCH_MAX_SAMPLES` (default 1001).
/// Returns every sample in nanoseconds.
fn measure(mut f: impl FnMut() -> Duration) -> Vec<u64> {
	let budget = Duration::from_millis(env_or("BENCH_MS", 400));
	let min = env_or("BENCH_MIN_SAMPLES", 11usize);
	let max = env_or("BENCH_MAX_SAMPLES", 1001usize).max(min);
	prime();
	let mut out = Vec::new();
	let mut total = Duration::ZERO;
	while (total < budget || out.len() < min) && out.len() < max {
		let d = f();
		total += d;
		out.push(d.as_nanos() as u64);
	}
	out
}

/// The instruction sets this host offers the kernels, as the record's `isa`.
fn isa() -> String {
	#[allow(unused_mut)]
	let mut v: Vec<&str> = vec![std::env::consts::ARCH];
	#[cfg(target_arch = "x86_64")]
	{
		if std::is_x86_feature_detected!("avx512f") {
			v.push("avx512f");
		}
		if std::is_x86_feature_detected!("avx2") {
			v.push("avx2");
		}
		if std::is_x86_feature_detected!("fma") {
			v.push("fma");
		}
	}
	#[cfg(target_arch = "aarch64")]
	{
		v.push("neon");
		#[cfg(target_os = "macos")]
		if std::process::Command::new("sysctl")
			.args(["-n", "hw.optional.arm.FEAT_SME"])
			.output()
			.is_ok_and(|o| o.stdout.starts_with(b"1"))
		{
			v.push("sme");
		}
	}
	v.join("+")
}

/// A JSON string literal.
fn js(s: &str) -> String {
	let mut out = String::from("\"");
	for c in s.chars() {
		match c {
			'"' => out.push_str("\\\""),
			'\\' => out.push_str("\\\\"),
			c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
			c => out.push(c),
		}
	}
	out.push('"');
	out
}

/// What every sample of one cell shares. The field names follow the raw-data record of
/// tensor4all/colmat-benchmark#152, so that its runner can ingest these samples later.
struct Cell<'a> {
	primitive: &'a str,
	dtype: &'a str,
	n: usize,
	col_stride: isize,
	scratch_bytes: usize,
	residual: f64,
}

/// The candidate name, the library revision it was built at (from `Cargo.lock`, by
/// `build.rs`) and the toolchain.
const CANDIDATE: &str = env!("DRIVER_BENCH_CANDIDATE");
const LIB_REVISION: &str = env!("DRIVER_BENCH_REVISION");
const TOOLCHAIN: &str = env!("DRIVER_BENCH_RUSTC");

/// Writes one JSONL record per sample of `cell` to stdout.
fn emit(cell: &Cell<'_>, samples: &[u64], isa: &str) {
	let stdout = std::io::stdout();
	let mut out = std::io::BufWriter::new(stdout.lock());
	let rep: usize = env_or("BENCH_REP", 0);
	let head = format!(
		concat!(
			"{{\"schema\":\"driver-bench/1\",\"primitive\":{},\"dtype\":{},",
			"\"m\":{n},\"n\":{n},\"k\":null,\"row_stride\":1,\"col_stride\":{},",
			"\"flags\":{{\"layout\":\"col-major\"}},\"candidate\":{},",
			"\"width_requested\":1,\"width_effective\":1,\"isa\":{},\"toolchain\":{},",
			"\"revisions\":{{{}:{}}},\"scratch_bytes\":{},\"residual\":{:e},\"rep\":{}"
		),
		js(cell.primitive),
		js(cell.dtype),
		cell.col_stride,
		js(CANDIDATE),
		js(isa),
		js(TOOLCHAIN),
		js(CANDIDATE),
		js(LIB_REVISION),
		cell.scratch_bytes,
		cell.residual,
		rep,
		n = cell.n,
	);
	for (i, ns) in samples.iter().enumerate() {
		writeln!(out, "{head},\"sample\":{i},\"ns\":{ns}}}").unwrap();
	}
}

/// The arguments: `<llt|lu> <f64|c64>`.
fn args() -> (String, String) {
	let mut a = std::env::args().skip(1);
	match (a.next(), a.next()) {
		(Some(p), Some(t))
			if ["llt", "lu"].contains(&p.as_str()) && ["f64", "c64"].contains(&t.as_str()) =>
		{
			(p, t)
		}
		_ => {
			eprintln!("usage: {} <llt|lu> <f64|c64>  (JSONL on stdout)", CANDIDATE);
			std::process::exit(2);
		}
	}
}
