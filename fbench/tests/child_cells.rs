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
    use std::os::unix::process::CommandExt;
    use std::process::Stdio;
    let csv = csv_path(name);
    let err = std::env::temp_dir().join(format!("fbench-{}-{name}.err", std::process::id()));
    let stderr = std::fs::File::create(&err).unwrap();
    let mut command = Command::new(env!("CARGO_BIN_EXE_fbench"));
    command
        .args([
            "run", "--threads", "1", "--n", "8", "--family", "gemm", "--dtype", "f64", "--rows",
            "colmat", "--reps", "1", "--prime-ms", "0", "--cell-timeout", "1", "--csv",
        ])
        .arg(&csv)
        .args(extra)
        .env_remove("FBENCH_PLACEMENT")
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
