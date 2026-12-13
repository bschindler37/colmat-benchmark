//! The parent/child contract of a cell, end to end: the cell's limit is enforced by killing the
//! child, broken output is never an `ok` row, and a cell that dies after its last result fails the
//! run. These run the real binary (`CARGO_BIN_EXE_fbench`), so the hidden `--cell-spec` path, the
//! kill and the settlement are what is tested.

#![cfg(unix)]

use std::path::PathBuf;
use std::process::Command;

fn csv_path(name: &str) -> PathBuf {
    std::env::temp_dir().join(format!("fbench-child-{}-{name}.csv", std::process::id()))
}

/// One `fbench run` over two orders and one family. `fake` selects the fake child and its variant
/// count; without it the real child runs the real build.
struct Run {
    code: Option<i32>,
    csv: Vec<Vec<String>>,
    /// The harness's stderr; the child inherits it, so a diagnostic the child prints is here.
    stderr: String,
    /// Pids still in the harness's process group the moment it exited, sampled before this test's
    /// own cleanup: a child the harness failed to kill is visible only until then.
    survivors: Vec<u32>,
}

fn run(name: &str, fake: Option<(&str, usize)>, extra: &[&str]) -> Run {
    run_with(name, fake, extra, &[], true)
}

/// `run` with extra environment, and optionally without the default `--cell-timeout 1`, so a cap
/// the suite declared (not the flag) is what ends the cell.
fn run_with(
    name: &str,
    fake: Option<(&str, usize)>,
    extra: &[&str],
    env: &[(&str, &str)],
    default_timeout: bool,
) -> Run {
    use std::os::unix::process::CommandExt;
    use std::process::Stdio;
    let csv = csv_path(name);
    let err = std::env::temp_dir().join(format!("fbench-{}-{name}.err", std::process::id()));
    let stderr = std::fs::File::create(&err).unwrap();
    let mut command = Command::new(env!("CARGO_BIN_EXE_fbench"));
    command
        .args([
            "run", "--threads", "1", "--n", "8", "--family", "gemm", "--dtype", "f64", "--rows",
            "colmat", "--reps", "1", "--prime-ms", "0",
        ])
        .args(if default_timeout { vec!["--cell-timeout", "1"] } else { vec![] })
        .arg("--csv")
        .arg(&csv)
        .args(extra)
        .env_remove("FBENCH_PLACEMENT")
        .env_remove("FBENCH_CELL_CAPS")
        .env_remove("FBENCH_CELL_OMIT")
        .envs(env.iter().copied())
        .stdout(Stdio::null())
        .stderr(Stdio::from(stderr))
        .process_group(0);
    if let Some((mode, variants)) = fake {
        command
            .env("FBENCH_CELL_CHILD", concat!(env!("CARGO_MANIFEST_DIR"), "/tests/fake_child.sh"))
            .env("FAKE_MODE", mode)
            .env("FAKE_N", variants.to_string());
    }
    let mut child = command.spawn().expect("spawn fbench");
    let group = child.id();
    let deadline = std::time::Instant::now() + std::time::Duration::from_secs(30);
    let survivors = loop {
        if let Some(_status) = child.try_wait().expect("try_wait") {
            let alive = group_members(group);
            // Cleanup: the harness is the writer of its rows, so anything it left behind is the
            // orphan this test is looking for.
            let _ = Command::new("kill")
                .args(["-KILL", &format!("-{group}")])
                .stdout(Stdio::null())
                .stderr(Stdio::null())
                .status();
            break alive;
        }
        assert!(
            std::time::Instant::now() < deadline,
            "{name}: fbench did not finish within 30 s"
        );
        std::thread::sleep(std::time::Duration::from_millis(50));
    };
    let code = child.wait().expect("wait fbench").code();
    let text = std::fs::read_to_string(&csv).unwrap_or_default();
    let stderr = std::fs::read_to_string(&err).unwrap_or_default();
    std::fs::remove_file(&csv).ok();
    std::fs::remove_file(&err).ok();
    Run {
        code,
        csv: records(&text),
        stderr,
        survivors,
    }
}

/// Pids in one process group. `ps` that cannot answer must fail the test, not report an empty group:
/// "nothing is alive" is the answer these tests are looking for.
fn group_members(group: u32) -> Vec<u32> {
    let out = Command::new("ps")
        .args(["-A", "-o", "pid=,pgid="])
        .output()
        .expect("ps -A -o pid=,pgid=");
    assert!(out.status.success(), "ps failed: {out:?}");
    String::from_utf8_lossy(&out.stdout)
        .lines()
        .filter_map(|line| {
            let mut fields = line.split_whitespace();
            let pid: u32 = fields.next()?.parse().ok()?;
            let pgid: u32 = fields.next()?.parse().ok()?;
            (pgid == group && pid != group).then_some(pid)
        })
        .collect()
}

/// CSV records, read the way Python's `csv` module reads by default: a bare CR or LF ends a record
/// only outside a quoted field.
fn records(text: &str) -> Vec<Vec<String>> {
    let mut records = Vec::new();
    let mut record: Vec<String> = Vec::new();
    let mut field = String::new();
    let mut quoted = false;
    let mut chars = text.chars().peekable();
    while let Some(c) = chars.next() {
        if quoted {
            if c == '"' {
                if chars.peek() == Some(&'"') {
                    chars.next();
                    field.push('"');
                } else {
                    quoted = false;
                }
            } else {
                field.push(c);
            }
            continue;
        }
        match c {
            '"' => quoted = true,
            ',' => record.push(std::mem::take(&mut field)),
            '\r' | '\n' => {
                if c == '\r' && chars.peek() == Some(&'\n') {
                    chars.next();
                }
                record.push(std::mem::take(&mut field));
                if !record.is_empty() {
                    records.push(std::mem::take(&mut record));
                }
            }
            other => field.push(other),
        }
    }
    if !field.is_empty() || !record.is_empty() {
        record.push(field);
        records.push(record);
    }
    records
}

fn statuses(run: &Run) -> Vec<String> {
    run.csv
        .iter()
        .skip(1)
        .map(|row| row.get(12).cloned().unwrap_or_default())
        .collect()
}

/// A run under its limit measures every variant and writes one `ok` row per order.
#[test]
fn a_finished_run_writes_one_ok_row_per_variant() {
    let run = run("ok", None, &["--cell-timeout", "60"]);
    assert_eq!(run.code, Some(0), "{:?}", run.csv);
    assert_eq!(statuses(&run), ["ok", "ok"], "{:?}", run.csv);
    assert!(
        run.survivors.is_empty(),
        "the harness left processes behind: {:?}",
        run.survivors
    );
}

/// **`vendor_workspace` reaches the written CSV row.** The unit tests check `Op::workspace`, the
/// `RESULT` parser and `Record::line` one at a time; this one reads the file the real binary wrote, so
/// a refactor that drops the field from any link of the chain (child line, parser, record, writer,
/// header) fails here. The column is the last one, its header names it, every row is as wide as the
/// header, and only the variant that reported a workspace carries it -- the others stay empty.
#[test]
fn the_vendor_workspace_reaches_the_csv_row() {
    let run = run("workspace", Some(("workspace", 3)), &["--cell-timeout", "60"]);
    assert_eq!(run.code, Some(0), "{:?}", run.csv);
    let header = &run.csv[0];
    assert_eq!(header.last().map(String::as_str), Some("vendor_workspace"), "{header:?}");
    let rows = &run.csv[1..];
    assert_eq!(rows.len(), 6, "two orders x three variants: {:?}", run.csv);
    for row in rows {
        assert_eq!(row.len(), header.len(), "a row narrower than the header: {row:?}");
    }
    let workspaces: Vec<&str> = rows.iter().map(|r| r.last().unwrap().as_str()).collect();
    let carried: Vec<&&str> = workspaces.iter().filter(|w| !w.is_empty()).collect();
    assert_eq!(carried.len(), 2, "variant 1 of each order carries it: {workspaces:?}");
    assert!(carried.iter().all(|w| **w == "ldswork=4;swork_cols=12;iwork=10"), "{workspaces:?}");
    // the note column is untouched: the workspace is not folded into the join key
    assert!(rows.iter().all(|r| r[13].is_empty()), "{:?}", run.csv);
}

/// A run that sized no workspace (the real child, a colmat `gemm` row) still writes the column, empty
/// on every row: the header is never conditional, so a reader can rely on it being there in any run
/// recorded from this harness on.
#[test]
fn a_run_without_a_workspace_writes_the_column_empty() {
    let run = run("no-workspace", None, &["--cell-timeout", "60"]);
    assert_eq!(run.code, Some(0), "{}", run.stderr);
    let header = &run.csv[0];
    assert_eq!(header.last().map(String::as_str), Some("vendor_workspace"), "{header:?}");
    for row in &run.csv[1..] {
        assert_eq!(row.len(), header.len(), "{row:?}");
        assert_eq!(row.last().map(String::as_str), Some(""), "{row:?}");
    }
}

/// The child measures the configuration the parent asked for. It used to run the build without ever
/// calling `configure_threads`, so it built the pool it liked (every core) while the row said
/// `threads=1`: the same cell, a different machine configuration. The child now configures itself --
/// pool, vendor thread count, the faer rows' parallelism -- and re-checks the result before it
/// builds anything, and it says what it ended up with.
///
/// The registry arm this repository builds in CI links no vendor library, so `--threads 2` is
/// refused outright (by the parent too, before this change); a vendor arm reports `vendor=Some(1)`.
/// The vendor field is asserted either way, because a `link-*` build is not the CI arm and this test
/// is not the place to pin which binary it was handed.
#[test]
fn the_child_measures_with_the_threads_it_was_given() {
    let run = run("threads", None, &["--cell-timeout", "60"]);
    assert_eq!(run.code, Some(0), "{}", run.stderr);
    assert_eq!(statuses(&run), ["ok", "ok"], "{:?}", run.csv);
    let configured = run.stderr.contains("CELL child threads=1 rayon=1 vendor=None")
        || run
            .stderr
            .contains("CELL child threads=1 rayon=1 vendor=Some(1)");
    assert!(
        configured,
        "the child must configure --threads and check it before it builds: {}",
        run.stderr
    );
}

/// The limit is enforced from outside: a child that never reports is killed, its cell is a `timeout`
/// row, the run fails, and nothing of the child is left.
#[test]
fn a_cell_past_its_limit_is_killed_and_leaves_no_child() {
    let run = run("kill", Some(("hang", 1)), &[]);
    assert_eq!(run.code, Some(1), "{:?}", run.csv);
    assert_eq!(statuses(&run), ["timeout", "timeout"], "{:?}", run.csv);
    assert!(
        run.survivors.is_empty(),
        "the harness killed the cell but left {:?} running",
        run.survivors
    );
}

/// A cell killed at its cap on its *last* variant leaves exactly one `timeout` row for it (#189): the
/// harness used to respawn a child for zero variants, which exited cleanly (the fake child does too, at
/// `from >= n`) and was recorded as a second, `failed` row for the same variant.
#[test]
fn a_cell_cut_on_its_last_variant_has_one_timeout_row() {
    let run = run("hang-last", Some(("hang_at_last", 2)), &[]);
    assert_eq!(run.code, Some(1), "{:?}", run.csv);
    assert_eq!(statuses(&run), ["ok", "timeout", "ok", "timeout"], "{:?}", run.csv);
}

/// A cap declared for the cell's shape applies when `--cell-timeout` is absent, and ends the cell.
#[test]
fn a_declared_cap_ends_the_cell_without_the_flag() {
    let run = run_with(
        "declared-cap",
        Some(("hang", 1)),
        &[],
        &[("FBENCH_CELL_CAPS", "gemm|8x8x8|*=1")],
        false,
    );
    assert_eq!(statuses(&run), ["timeout", "timeout"], "{:?}", run.csv);
}

/// An explicit `--cell-timeout` beats a declared cap: the cap says 60 s, the flag says 1 s, and the
/// hanging child is cut at 1 s (the note carries the value that decided). With the flag ignored the
/// cell would hang for the cap and the run would take 60 s.
#[test]
fn an_explicit_cell_timeout_beats_a_declared_cap() {
    let run = run_with(
        "explicit-beats-cap",
        Some(("hang", 1)),
        &["--cell-timeout", "1"],
        &[("FBENCH_CELL_CAPS", "gemm|8x8x8|*=60")],
        false,
    );
    assert_eq!(statuses(&run), ["timeout", "timeout"], "{:?}", run.csv);
    let note = run.csv.get(1).and_then(|row| row.get(13)).cloned().unwrap_or_default();
    assert!(note.contains("timeout 1"), "{note}");
}

/// A cap with a row axis binds the row it names: with no flag, the declared 1 s cap for the colmat row
/// cuts the hanging child (the flat default is 3600 s, so only the cap can end it in time).
#[test]
fn a_cap_with_a_row_axis_binds_the_named_row() {
    let run = run_with(
        "cap-row-axis",
        Some(("hang", 1)),
        &[],
        &[("FBENCH_CELL_CAPS", "gemm|8x8x8|*|colmat=1")],
        false,
    );
    assert_eq!(statuses(&run), ["timeout", "timeout"], "{:?}", run.csv);
    let note = run.csv.get(1).and_then(|row| row.get(13)).cloned().unwrap_or_default();
    assert!(note.contains("timeout 1"), "{note}");
}

/// A declared omission is a `skipped` row that says so, not a missing cell and not a failure.
#[test]
fn a_declared_omission_is_a_skipped_row_with_its_reason() {
    let run = run_with(
        "omit",
        None,
        &[],
        &[("FBENCH_CELL_OMIT", "gemm|8x8x8|*=does not fit the wall")],
        true,
    );
    assert_eq!(run.code, Some(0), "{:?}", run.csv);
    assert_eq!(statuses(&run), ["skipped", "skipped"], "{:?}", run.csv);
    let note = run.csv.get(1).and_then(|row| row.get(13)).cloned().unwrap_or_default();
    assert!(note.contains("does not fit the wall"), "{note}");
}

/// Broken output is never an `ok` row: a line with a field too many, and one whose sample is not a
/// number, each close their cell as `failed` and fail the run.
#[test]
fn broken_output_is_never_an_ok_row() {
    for (name, mode) in [("bad-result", "bad_result"), ("bad-numbers", "bad_numbers")] {
        let run = run(name, Some((mode, 1)), &[]);
        assert_eq!(run.code, Some(1), "{mode}: {:?}", run.csv);
        assert_eq!(statuses(&run), ["failed", "failed"], "{mode}: {:?}", run.csv);
    }
}

/// Each numeric position is checked for finiteness on its own (#64): the old `bad_numbers` fixture's
/// sample was `garbage`, so it failed to *parse* and the NaN/inf/negative checks were never reached.
/// Here every other field is valid and the sample is a number the syntax accepts, so only the finiteness
/// check can reject it (the note names it).
#[test]
fn a_non_finite_or_negative_sample_is_rejected_by_the_finiteness_check() {
    for (name, mode) in [("nan", "nan_sample"), ("inf", "inf_sample"), ("neg", "neg_sample")] {
        let run = run(name, Some((mode, 1)), &[]);
        assert_eq!(run.code, Some(1), "{mode}: {:?}", run.csv);
        assert_eq!(statuses(&run), ["failed", "failed"], "{mode}: {:?}", run.csv);
        let note = run.csv.get(1).and_then(|row| row.get(13)).cloned().unwrap_or_default();
        assert!(note.contains("not a finite non-negative number"), "{mode}: {note}");
    }
}

/// A SKIP after a respawn is a protocol error for the pending variant (#62): it used to be taken for a
/// build-level skip, which wrote a second terminal row for the cut variant's successor and dropped the
/// remaining variants. Variant 1 is cut, variant 2's replacement child says SKIP, variant 3 must still
/// run: exactly one terminal row per variant, per order.
#[test]
fn a_skip_after_a_respawn_fails_its_variant_and_the_rest_still_run() {
    let run = run("skip-respawn", Some(("skip_on_respawn", 3)), &[]);
    assert_eq!(run.code, Some(1), "{:?}", run.csv);
    assert_eq!(
        statuses(&run),
        ["timeout", "failed", "ok", "timeout", "failed", "ok"],
        "{:?}",
        run.csv
    );
    let note = run.csv.get(2).and_then(|row| row.get(13)).cloned().unwrap_or_default();
    assert!(note.contains("not a build-level skip"), "{note}");
}

/// A child that floods stdout with one endless line cannot grow the parent without bound (#63): the
/// line is capped, the cell is closed as `failed`, and the row says the line was too long rather than
/// cutting it silently. With a 3600 s limit the old reader would buffer until the child ended.
#[test]
fn an_endless_line_closes_the_cell_as_failed_and_is_marked() {
    let run = run_with(
        "huge-line",
        Some(("huge_line", 1)),
        &["--cell-timeout", "3600"],
        &[],
        false,
    );
    assert_eq!(run.code, Some(1), "{:?}", run.csv);
    assert_eq!(statuses(&run), ["failed", "failed"], "{:?}", run.csv);
    let note = run.csv.get(1).and_then(|row| row.get(13)).cloned().unwrap_or_default();
    assert!(note.contains("longer than") && note.contains("truncated"), "{note}");
    assert!(run.survivors.is_empty(), "left {:?} running", run.survivors);
}

/// The last cell's row is held until the child's exit is known: a child that reports every result and
/// then dies leaves a `failed` row, not an `ok` one.
#[test]
fn a_final_child_that_dies_after_its_last_result_fails_the_run() {
    let run = run("crash-after-last", Some(("crash_after_last", 1)), &[]);
    assert_eq!(run.code, Some(1), "{:?}", run.csv);
    assert_eq!(statuses(&run), ["failed", "failed"], "{:?}", run.csv);
    let note = run.csv.get(1).and_then(|row| row.get(13)).cloned().unwrap_or_default();
    assert!(note.contains("did not complete"), "{note}");
}

/// The same when the final child hangs instead of exiting: it is killed, its row is `failed`, and the
/// run fails -- a killed cell is not a measurement.
#[test]
fn a_final_child_that_hangs_is_killed_and_the_run_fails() {
    let run = run("final-hang", Some(("hang_after", 1)), &[]);
    assert_eq!(run.code, Some(1), "{:?}", run.csv);
    assert_eq!(statuses(&run), ["failed", "failed"], "{:?}", run.csv);
    assert!(
        run.survivors.is_empty(),
        "the harness left {:?} running",
        run.survivors
    );
}

/// The path of a sidecar the harness writes beside the run's CSV.
fn sidecar(name: &str, suffix: &str) -> String {
    std::fs::read_to_string(format!("{}{suffix}", csv_path(name).display())).unwrap_or_default()
}

/// #65: every way a child can end without a clean exit fails the run, and the record says so. A
/// child that exits non-zero before reporting, one that is SIGKILLed from outside (before and after
/// its last result), and one that outlives the cell's timeout: each is a non-zero run, no `ok` row,
/// and a `.partial` marker next to the CSV, so rows written before the kill are never mistaken for a
/// finished run.
#[test]
fn every_abnormal_child_end_fails_the_run_and_marks_it_partial() {
    for (name, mode, expect) in [
        ("exit-nonzero", "crash_first", "failed"),
        ("sigkill-early", "kill_self", "failed"),
        ("sigkill-late", "kill_after_last", "failed"),
        ("timeout", "hang", "timeout"),
    ] {
        let run = run(name, Some((mode, 1)), &[]);
        assert_eq!(run.code, Some(1), "{mode}: {:?}", run.csv);
        assert_eq!(statuses(&run), [expect, expect], "{mode}: {:?}", run.csv);
        let marker = sidecar(name, ".partial");
        assert!(marker.contains("partial: true"), "{mode}: no partial marker: {marker:?}");
        assert!(marker.contains(&format!("{expect}=2")), "{mode}: {marker}");
        assert!(run.survivors.is_empty(), "{mode}: {:?}", run.survivors);
    }
}

/// A SIGKILLed child's row says which signal ended it, not just that it failed.
#[test]
fn a_sigkilled_child_names_the_signal_in_its_row() {
    let run = run("sigkill-note", Some(("kill_after_last", 1)), &[]);
    let note = run.csv.get(1).and_then(|row| row.get(13)).cloned().unwrap_or_default();
    assert!(note.contains("9") || note.to_lowercase().contains("kill"), "{note}");
}

/// A finished run has no partial marker (a stale one from an earlier attempt is removed), and every
/// run records the CPU set it was observed to run on.
#[test]
fn a_finished_run_has_no_marker_and_records_its_observed_affinity() {
    let name = "observed";
    std::fs::write(format!("{}.partial", csv_path(name).display()), "partial: true\n").unwrap();
    let run = run(name, None, &["--cell-timeout", "60"]);
    assert_eq!(run.code, Some(0), "{}", run.stderr);
    assert_eq!(sidecar(name, ".partial"), "", "a finished run must not carry a partial marker");
    let report = sidecar(name, ".affinity");
    let allowed = std::fs::read_to_string("/proc/self/status").unwrap();
    let cpus = allowed.lines().find_map(|l| l.strip_prefix("Cpus_allowed_list:")).unwrap().trim();
    assert!(report.contains(&format!("observed_cpus: {cpus}")), "{report}");
    assert!(!report.contains("placement:"), "no wrapper said who placed it: {report}");
    assert!(report.contains("amd_pstate_highest_perf:"), "{report}");
    assert!(run.stderr.contains("CELL affinity observed_cpus:"), "{}", run.stderr);
}

/// Library-only builds must accept parallel budgets without configuring an absent vendor.
#[cfg(not(any(feature = "link-mkl", feature = "link-openblas", feature = "link-openblas-system", feature = "link-aocl")))]
#[test]
fn library_only_svd_accepts_parallel_budgets() {
    for threads in ["4", "8"] {
        let output = std::process::Command::new(env!("CARGO_BIN_EXE_fbench"))
            .args(["verify", "--threads", threads, "--n", "64", "--dtype", "f64",
                   "--family", "svd_values,svd_thin", "--rows", "colmat"])
            .output()
            .unwrap();
        assert!(output.status.success(), "{}", String::from_utf8_lossy(&output.stderr));
        assert!(String::from_utf8_lossy(&output.stdout).contains("all comparisons within tolerance"));
    }
}

/// An omission with a row axis skips only the named row: the same cell on `colmat` is still run.
#[test]
fn an_omission_with_a_row_axis_skips_only_that_row() {
    let run = run_with(
        "omit-row-axis",
        Some(("fast", 1)),
        &["--rows", "colmat,faer"],
        &[("FBENCH_CELL_OMIT", "gemm|8x8x8|*|faer=vendor route only")],
        true,
    );
    let rows: Vec<(String, String)> = run
        .csv
        .iter()
        .skip(1)
        .map(|r| (r[8].clone(), r[12].clone()))
        .collect();
    assert!(rows.contains(&("colmat".into(), "ok".into())), "{rows:?}");
    assert!(rows.contains(&("faer".into(), "skipped".into())), "{rows:?}");
}
