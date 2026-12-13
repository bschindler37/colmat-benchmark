//! The uniform operation a measurement loop drives, independent of provider.
//!
//! A provider arm builds an `Op` for a case out of three closures over its own
//! state: `prepare` restores the caller-visible inputs, `run` performs the
//! measured operation, and `check` verifies the result against that provider's
//! own contract. Keeping the three separate is what lets the timing loop clock
//! only `run`, prepare and restore outside the clock, and still verify the exact
//! state the timed call left behind.

/// The parallelism of the measured call, lent to the loop's `run` closures.
///
/// The measured library's `Par` is not `Copy` from 0.25 on (a team is exclusive authority over
/// reserved members), so a row cannot build one per call from a copyable configuration: the timing
/// loop owns the row's parallelism and lends it. `None` is a row with no team (a budget of one
/// thread, or any provider that is not the fork); the fork's `run` closures hand it a
/// [`Token::Fork`] when the harness was built for the team API (`fork-team`, see
/// `scripts/build_for_faer_rev.sh`).
pub enum Token<'a> {
    /// no team: the row's call is sequential (a budget of one thread, a provider that is not the
    /// fork, or a harness built for a fork without the team API)
    None(core::marker::PhantomData<&'a ()>),
    #[cfg(feature = "fork-team")]
    Fork(colmat::Par<'a>),
}

impl Token<'_> {
    /// The token of a row that carries no team.
    pub fn none() -> Token<'static> {
        Token::None(core::marker::PhantomData)
    }

    pub fn reborrow(&mut self) -> Token<'_> {
        match self {
            Token::None(_) => Token::none(),
            #[cfg(feature = "fork-team")]
            Token::Fork(par) => Token::Fork(par.reborrow()),
        }
    }
}

/// The three steps of an operation over one state, type-erased. `Send` because the timing loop
/// may run inside a held spindle worker group, whose entry requires it; every provider's state is
/// plain buffers.
trait Steps: Send {
    fn prepare(&mut self) -> Result<(), String>;
    fn run(&mut self, token: Token<'_>) -> Result<(), String>;
    fn check(&mut self) -> Result<(), String>;
}

struct Closures<S, P, R, C> {
    state: S,
    prepare: P,
    run: R,
    check: C,
}

impl<S, P, R, C> Steps for Closures<S, P, R, C>
where
    S: Send,
    P: Fn(&mut S) -> Result<(), String> + Send,
    R: for<'a> Fn(&mut S, Token<'a>) -> Result<(), String> + Send,
    C: Fn(&mut S) -> Result<(), String> + Send,
{
    fn prepare(&mut self) -> Result<(), String> {
        (self.prepare)(&mut self.state)
    }
    fn run(&mut self, token: Token<'_>) -> Result<(), String> {
        (self.run)(&mut self.state, token)
    }
    fn check(&mut self) -> Result<(), String> {
        (self.check)(&mut self.state)
    }
}

/// A provider operation for one case.
pub struct Op {
    /// A truthful note recorded in the CSV (`block`, or why a route differs).
    pub note: String,
    /// The vendor workspace this op sized at construction, recorded in the CSV's
    /// `vendor_workspace` column. Empty for every op but the vendor `?trsyl3` rows, which carry
    /// what the routine's own `LDSWORK = -1` query returned. It is not part of the note: the note
    /// is the join key (`KEY` in `scripts/gen_comparison.py`), and a vendor note that differed from
    /// colmat's would drop the pair from the page.
    pub workspace: String,
    steps: Box<dyn Steps>,
}

impl Op {
    /// The same operation with `run` replaced by a no-op: the test that proves every `check`
    /// rejects a result that was never computed.
    #[cfg(test)]
    pub fn without_run(self) -> Op {
        struct NoRun(Box<dyn Steps>);
        impl Steps for NoRun {
            fn prepare(&mut self) -> Result<(), String> {
                self.0.prepare()
            }
            fn run(&mut self, _token: Token<'_>) -> Result<(), String> {
                Ok(())
            }
            fn check(&mut self) -> Result<(), String> {
                self.0.check()
            }
        }
        Op {
            note: self.note,
            workspace: self.workspace,
            steps: Box::new(NoRun(self.steps)),
        }
    }
    /// The same op, recording `workspace` in the CSV's `vendor_workspace` column.
    pub fn with_workspace(mut self, workspace: String) -> Op {
        self.workspace = workspace;
        self
    }
    pub fn prepare(&mut self) -> Result<(), String> {
        self.steps.prepare()
    }
    pub fn run(&mut self, token: Token<'_>) -> Result<(), String> {
        self.steps.run(token)
    }
    pub fn check(&mut self) -> Result<(), String> {
        self.steps.check()
    }
}

/// Build an [`Op`] whose three closures share one state.
pub fn op_from<S: Send + 'static>(
    state: S,
    note: String,
    prepare: impl Fn(&mut S) -> Result<(), String> + Send + 'static,
    run: impl for<'a> Fn(&mut S, Token<'a>) -> Result<(), String> + Send + 'static,
    check: impl Fn(&mut S) -> Result<(), String> + Send + 'static,
) -> Op {
    Op {
        note,
        workspace: String::new(),
        steps: Box::new(Closures {
            state,
            prepare,
            run,
            check,
        }),
    }
}

#[cfg(test)]
mod tests {
    use super::Token;
    use crate::{
        backend,
        shared::{Case, Dtype, Order},
        vendor,
    };
    use std::panic::{catch_unwind, AssertUnwindSafe};
    use std::sync::{Mutex, MutexGuard};

    /// A counting allocator, armed only by `no_row_allocates_inside_run`.
    ///
    /// The counter is thread-local and `const`-initialised without a destructor, so reading it
    /// from inside the allocator cannot itself allocate or register a TLS destructor, and a
    /// neighbouring test thread's allocations are not counted.
    ///
    /// What this **cannot** see: an allocation the measured library makes in C. LAPACKE's own
    /// wrappers call `LAPACKE_malloc` -> libc `malloc`
    /// (`netlib-src/source/LAPACKE/src/lapacke_dgesdd.c`), which no Rust allocator observes. The
    /// vendor side of "nothing is allocated inside the clock" is therefore enforced by
    /// construction instead -- the `_work` entry points with a caller-owned workspace, and the
    /// column-major-only route, both in `lapack.rs` -- and this test guards the other half: the
    /// harness itself must never allocate or free on a row's behalf (the `to_vec()`-inside-`run`
    /// class of bug the audit found). docs/reliable-measurement.md states the same limit.
    mod alloc_probe {
        use std::alloc::{GlobalAlloc, Layout, System};
        use std::cell::Cell;

        thread_local! {
            static COUNTS: Cell<(usize, usize)> = const { Cell::new((0, 0)) };
        }

        pub struct Counting;

        impl Counting {
            fn add(alloc: bool) {
                let _ = COUNTS.try_with(|c| {
                    let (a, f) = c.get();
                    c.set(if alloc { (a + 1, f) } else { (a, f + 1) });
                });
            }
        }

        /// The `(allocations, frees)` this thread made since the last call.
        pub fn take() -> (usize, usize) {
            COUNTS.with(|c| c.replace((0, 0)))
        }

        // SAFETY: forwarding to `System` with the same layout, counting around it.
        unsafe impl GlobalAlloc for Counting {
            unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
                Self::add(true);
                unsafe { System.alloc(layout) }
            }
            unsafe fn alloc_zeroed(&self, layout: Layout) -> *mut u8 {
                Self::add(true);
                unsafe { System.alloc_zeroed(layout) }
            }
            unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) {
                Self::add(false);
                unsafe { System.dealloc(ptr, layout) }
            }
            unsafe fn realloc(&self, ptr: *mut u8, layout: Layout, new_size: usize) -> *mut u8 {
                Self::add(true);
                unsafe { System.realloc(ptr, layout, new_size) }
            }
        }
    }

    #[global_allocator]
    static ALLOC: alloc_probe::Counting = alloc_probe::Counting;

    /// Every family the harness times, shared by the tests below so that a family cannot be
    /// probed by one test and forgotten by another.
    const FAMILIES: &[&str] = &[
        "gemm",
        "qr_factor",
        "qr",
        "ql",
        "rq",
        "lq",
        "qp3",
        "polar_svd",
        "lu",
        "full_piv_lu",
        "cholesky",
        "cholesky_upper",
        "solve",
        "triangular_solve",
        "svd_values",
        "svd_thin",
        "svd_full",
        "eigh",
        "householder_apply",
        "eig",
        "eig_diag",
        "eig_triu",
        "schur",
        "schur_diag",
        "schur_triu",
    ];

    /// The families whose vendor route is a LAPACK driver, and therefore column-major only
    /// (`lapack.rs`, `DRIVER_FAMILIES`).
    const DRIVER_FAMILIES: &[&str] = &[
        "lu",
        "full_piv_lu",
        "solve",
        "cholesky",
        "cholesky_upper",
        "qr_factor",
        "qr",
        "ql",
        "rq",
        "lq",
        "qp3",
        "polar_svd",
        "svd_values",
        "svd_thin",
        "svd_full",
        "eigh",
        "householder_apply",
        "eig",
        "eig_diag",
        "eig_triu",
        "schur",
        "schur_diag",
        "schur_triu",
    ];

    /// The families whose vendor route is a CBLAS level-3 call, measured in both orders: the
    /// row-major entry point moves no data (`lapack.rs`).
    const BLAS_FAMILIES: &[&str] = &["gemm", "triangular_solve"];

    /// The families a faer row times twice: the owning route as the labelled `api-inclusive` row,
    /// and the allocation-free route as the primary (empty note) row.
    const TWO_ROUTE_FAMILIES: &[&str] = &[
        "lu",
        "full_piv_lu",
        "cholesky",
        "solve",
        "qr",
        "svd_values",
        "svd_thin",
        "eigh",
    ];

    /// The thread budget is process-wide (`backend::fork::set_threads`), and the test runner runs
    /// tests on several threads: a test that sets it holds this for its whole body, or another
    /// test's `set_threads(1)` lands between this test's workspace query and its call (a scratch
    /// sized for one thread handed to a two-member team).
    static BUDGET: Mutex<()> = Mutex::new(());

    fn hold_budget() -> MutexGuard<'static, ()> {
        BUDGET
            .lock()
            .unwrap_or_else(|poisoned| poisoned.into_inner())
    }

    /// Every fork family's timed call runs on the token it is lent. A call that builds its own
    /// `Par` instead (`verify_par` is `Par::Seq` under `fork-team`) measures a sequential call at
    /// every thread count, which the fork `lu` and `solve` rows did until this test.
    #[cfg(feature = "fork-team")]
    #[test]
    fn fork_calls_run_on_the_lent_team() {
        use colmat::utils::team::stats;
        let _budget = hold_budget();
        let threads = 2;
        backend::fork::set_threads(threads);
        for family in [
            "gemm",
            "qr_factor",
            "qr",
            "ql",
            "rq",
            "lq",
            "qp3",
            "polar_svd",
            "polar_qdwh",
            "lu",
            "full_piv_lu",
            "cholesky",
            "solve",
            "triangular_solve",
            "svd_values",
            "svd_thin",
            "svd_full",
            "eigh",
            "householder_apply",
        ] {
            for order in [Order::C, Order::F] {
                // a one-column triangular solve is a matvec, which faer keeps sequential at 256
                let n = if family == "triangular_solve" {
                    2048
                } else {
                    256
                };
                let case = Case {
                    m: n,
                    n,
                    k: if family == "gemm" { Some(n) } else { None },
                    batch: 1,
                };
                for mut op in crate::ops_for(crate::ROW_COLMAT, Dtype::F64, family, case, order).unwrap()
                {
                    op.prepare().unwrap();
                    let s = colmat::team::with_team(threads, |par| {
                        stats::enable(true);
                        let _ = stats::take();
                        op.run(Token::Fork(par)).unwrap();
                        stats::enable(false);
                        stats::take()
                    });
                    op.check().unwrap();
                    let team = s.run[2..].iter().sum::<usize>()
                        + s.split[2..].iter().sum::<usize>()
                        + s.gemm_tiled
                        + s.gemm_team_kernel;
                    assert!(
                        team > 0,
                        "colmat {family} {} {}: no team dispatch ({s:?})",
                        order.label(),
                        op.note
                    );
                }
            }
        }
        backend::fork::set_threads(1);
    }

    #[test]
    fn checks_reject_a_missing_execution() {
        let _budget = hold_budget();
        backend::fork::set_threads(1);
        backend::upstream::set_threads(1);
        if vendor::NAME != "none" {
            vendor::set_threads(1).unwrap();
        }
        for row in crate::engine_rows() {
            for &family in FAMILIES {
                for dtype in [Dtype::F64, Dtype::C64] {
                    for order in [Order::C, Order::F] {
                        let case = Case {
                            m: 8,
                            n: 8,
                            k: if family == "gemm" { Some(8) } else { None },
                            batch: 2,
                        };
                        // a route the arm does not have (a vendor C-order driver cell, a family
                        // with no LAPACK route) is a skip, never a measurement
                        let ops = match crate::ops_for(&row, dtype, family, case, order) {
                            Ok(ops) => ops,
                            Err(_) => continue,
                        };
                        // householder_apply times both public forms; a colmat or faer row times
                        // the two-route families through the owning method and the
                        // allocation-free route.
                        let expected = match family {
                            "householder_apply" | "polar_svd" => 2,
                            _ if (row == crate::ROW_COLMAT || row == crate::ROW_FAER)
                                && TWO_ROUTE_FAMILIES.contains(&family) =>
                            {
                                2
                            }
                            _ => 1,
                        };
                        assert_eq!(ops.len(), expected);
                        for mut op in ops {
                            op.prepare().unwrap();
                            op.run(crate::op::Token::none()).unwrap();
                            op.check().unwrap();
                            let mut op = op.without_run();
                            op.prepare().unwrap();
                            op.run(crate::op::Token::none()).unwrap();
                            // Missing retained output may fail with Err or bounds panic;
                            // recomputing a fresh correct answer must never pass.
                            let result = catch_unwind(AssertUnwindSafe(|| op.check()));
                            assert!(
                                !matches!(result, Ok(Ok(()))),
                                "{row} {family} {} {} {} checked a replacement result",
                                dtype.label(),
                                order.label(),
                                op.note
                            );
                        }
                    }
                }
            }
        }
    }

    /// The process-wide budgets a test cell runs under, set together the way `configure_threads`
    /// sets them (the Rayon pool aside, which is global and built once per process).
    fn set_budget(threads: usize) {
        backend::fork::set_threads(threads);
        backend::upstream::set_threads(threads);
        if vendor::NAME != "none" {
            vendor::set_threads(threads).unwrap();
        }
    }

    /// Sets a budget and restores 1T when dropped, so a failing assertion cannot leave the next
    /// test (which recovers the poisoned `BUDGET`) running at another budget.
    struct Budget(#[allow(dead_code)] MutexGuard<'static, ()>);

    impl Budget {
        fn hold(threads: usize) -> Budget {
            let guard = hold_budget();
            set_budget(threads);
            Budget(guard)
        }
        fn set(&self, threads: usize) {
            set_budget(threads);
        }
    }

    impl Drop for Budget {
        fn drop(&mut self) {
            set_budget(1);
        }
    }

    /// **The check reads the last timed repetition, and nothing runs in between.** The no-op test
    /// below cannot see an extra untimed `run` slipped in before the check (a no-op run is a no-op
    /// either way), so this drives `measure_row` with an op that logs every step and the kind of
    /// token each `run` was lent: with no priming, the exact sequence must be the timed
    /// repetitions, the check, and the restoring `prepare`, and the run the check follows must
    /// have had the row's team (a `colmat` row at 2T under the team API).
    #[test]
    fn check_follows_the_last_timed_run() {
        let _budget = Budget::hold(2);
        use std::sync::{Arc, Mutex as StdMutex};
        let events: Arc<StdMutex<Vec<&'static str>>> = Arc::default();
        let mut op = super::op_from(
            events.clone(),
            String::new(),
            |e| {
                e.lock().unwrap().push("prepare");
                Ok(())
            },
            |e, token| {
                e.lock().unwrap().push(match token {
                    Token::None(_) => "run:none",
                    #[cfg(feature = "fork-team")]
                    Token::Fork(_) => "run:team",
                });
                Ok(())
            },
            |e| {
                e.lock().unwrap().push("check");
                Ok(())
            },
        );
        let mut phases = crate::timing::Phases::default();
        let samples = crate::measure_row(crate::ROW_COLMAT, 2, &mut op, 0, 3, &mut phases).unwrap();
        assert_eq!(samples.len(), 3);
        let run = if cfg!(feature = "fork-team") {
            "run:team"
        } else {
            "run:none"
        };
        assert_eq!(
            *events.lock().unwrap(),
            ["prepare", run, "prepare", run, "prepare", run, "check", "prepare"]
        );
    }

    /// **The timed loop's own check rejects a result it did not compute, at every budget.**
    ///
    /// The verdict a published row carries is the check `measure_row` runs on the state the last
    /// timed repetition left behind, after the row's reservation is released. This replaces `run`
    /// with a no-op and drives the cell through `measure_row` itself -- priming, the timed
    /// repetitions and the check, on the row's real token (a `colmat` team at 2T) -- and requires
    /// the row to fail: a check that passed here would be accepting a result nothing computed
    /// (for instance one it recomputed itself). That the check reads the *last timed* run, with no
    /// other `run` in between, is `check_follows_the_last_timed_run`. The positive control (the
    /// real `run`) must pass on the same path, so a check that rejects everything cannot satisfy
    /// this test either. Both budgets, because a 2T row holds its team or worker group around the
    /// timed loop and releases it before the check.
    #[test]
    fn timed_check_rejects_a_missing_execution() {
        let budget = Budget::hold(1);
        for threads in [1, 2] {
            budget.set(threads);
            for row in crate::engine_rows() {
                for &family in FAMILIES {
                    for dtype in [Dtype::F64, Dtype::C64] {
                        for order in [Order::C, Order::F] {
                            let case = Case {
                                m: 8,
                                n: 8,
                                k: if family == "gemm" { Some(8) } else { None },
                                batch: 2,
                            };
                            let Ok(ops) = crate::ops_for(&row, dtype, family, case, order) else {
                                continue;
                            };
                            for mut op in ops {
                                let mut phases = crate::timing::Phases::default();
                                crate::measure_row(&row, threads, &mut op, 0, 2, &mut phases)
                                    .unwrap_or_else(|e| {
                                        panic!(
                                            "{row} {family} {} {} {threads}T {}: the real run \
                                             failed its timed check: {e}",
                                            dtype.label(),
                                            order.label(),
                                            op.note
                                        )
                                    });
                                let mut op = op.without_run();
                                let result = catch_unwind(AssertUnwindSafe(|| {
                                    crate::measure_row(&row, threads, &mut op, 0, 2, &mut phases)
                                }));
                                assert!(
                                    !matches!(result, Ok(Ok(_))),
                                    "{row} {family} {} {} {threads}T {}: the timed check passed \
                                     a result the timed run never computed",
                                    dtype.label(),
                                    order.label(),
                                    op.note
                                );
                            }
                        }
                    }
                }
            }
        }
    }

    /// **The verification census executes a cell on the row's own token.** It used to run every
    /// op on `Token::none()`, which under the team API is `Par::Seq`: the `colmat` census at 4T and
    /// at 8T was the same sequential execution twice and never touched the team path the timed loop
    /// measures. `verify_once` lends the census the token `measure_row` lends, so a `colmat` census
    /// at a budget above one must dispatch on the team.
    #[cfg(feature = "fork-team")]
    #[test]
    fn census_runs_on_the_row_team() {
        use colmat::utils::team::stats;
        let threads = 2;
        let _budget = Budget::hold(threads);
        let case = Case {
            m: 256,
            n: 256,
            k: Some(256),
            batch: 1,
        };
        for mut op in crate::ops_for(crate::ROW_COLMAT, Dtype::F64, "gemm", case, Order::F).unwrap()
        {
            stats::enable(true);
            let _ = stats::take();
            let (outcome, _, _) = crate::verify_once(crate::ROW_COLMAT, threads, &mut op);
            stats::enable(false);
            let s = stats::take();
            outcome.unwrap();
            let team = s.run[2..].iter().sum::<usize>()
                + s.split[2..].iter().sum::<usize>()
                + s.gemm_tiled
                + s.gemm_team_kernel;
            assert!(team > 0, "the colmat census ran no team region ({s:?})");
        }
    }

    /// **Nothing is allocated or freed inside a timed `run`, on any row.**
    ///
    /// This is the guard for the defect the 2026-11-06 audit found and that the fair-comparison
    /// rule exists to prevent: a `to_vec()`/`Vec` built inside the clock on one arm and prepared
    /// outside it on the other. Every row's `run` is executed single-threaded (`Token::none()` is
    /// `Par::Seq`, `backend.rs`), which is what makes the counter exact: the measured call runs on
    /// this thread and allocates nothing there. A library's own threaded-path allocation is not in
    /// scope here and is declared in `benchmarks/suites/colmat-kernels.yaml` (known blind spots).
    #[test]
    fn no_row_allocates_inside_run() {
        let _budget = hold_budget();
        backend::fork::set_threads(1);
        backend::upstream::set_threads(1);
        if vendor::NAME != "none" {
            vendor::set_threads(1).unwrap();
        }
        // The cells a primary ratio is formed from: column-major everywhere (the vendor's driver
        // route), plus row-major `gemm` and `triangular_solve`, the CBLAS families the vendor
        // also measures row-major. A
        // row-major LAPACK-driver cell has no vendor counterpart (it is a skip, `lapack.rs`), and
        // the colmat row may allocate its own column-major copy inside the library call there
        // (`lu/partial_pivoting/factor.rs:396-418`), a declared blind spot in
        // benchmarks/suites/colmat-kernels.yaml, not a harness allocation.
        for (order, families) in [(Order::F, FAMILIES), (Order::C, BLAS_FAMILIES)] {
            for row in crate::engine_rows() {
                for family in families {
                    // `cholesky_upper` times the colmat LLT on the row-major view of a
                    // column-major buffer, where the fork stages the factor through a
                    // column-major copy it allocates inside its own call (colmat-rs#272 names that
                    // staging copy): the library's cost, charged to it, and a declared blind spot
                    // in benchmarks/suites/colmat-kernels-regimes.yaml, not a harness allocation.
                    if *family == "cholesky_upper" {
                        continue;
                    }
                    for dtype in [Dtype::F64, Dtype::C64] {
                        let case = Case {
                            m: 8,
                            n: 8,
                            k: if *family == "gemm" { Some(8) } else { None },
                            batch: 1,
                        };
                        let ops = match crate::ops_for(&row, dtype, family, case, order) {
                            Ok(ops) => ops,
                            // a route the arm does not have (a vendor C-order driver cell, a
                            // family with no LAPACK route) is a skip, never a measurement
                            Err(_) => continue,
                        };
                        for mut op in ops {
                            // The `api-inclusive` row is the owning route by definition: the
                            // library allocates its outputs and its scratch inside the timed call.
                            // It is a labelled secondary row and is excluded here; every primary
                            // (empty-note) row must be allocation-free.
                            if op.note == "api-inclusive" {
                                continue;
                            }
                            op.prepare().unwrap();
                            let _ = alloc_probe::take();
                            op.run(Token::none()).unwrap();
                            let (allocs, frees) = alloc_probe::take();
                            assert_eq!(
                                (allocs, frees),
                                (0, 0),
                                "{row} {family} {} {}: {allocs} allocations and {frees} frees \
                                 inside the timed run",
                                dtype.label(),
                                order.label(),
                            );
                            op.check().unwrap();
                        }
                    }
                }
            }
        }
    }

    /// **A LAPACK driver is called column-major only.** LAPACKE's row-major path allocates a
    /// transposed copy and transposes in and out of it inside the call, in every `_work` variant
    /// (reference `lapacke_dgeqrf_work.c:70-92`), so a C-order driver cell has no route that
    /// leaves the clock free of allocation and conversion. The vendor row must therefore report
    /// that cell as skipped rather than measure it, while `gemm` keeps both orders (CBLAS's
    /// row-major entry point moves no data).
    #[test]
    fn vendor_drivers_are_column_major_only() {
        let _budget = hold_budget();
        if vendor::NAME == "none" {
            return;
        }
        let row = crate::lapack::row_name().to_owned();
        for family in DRIVER_FAMILIES {
            let cell = |order| {
                crate::ops_for(
                    &row,
                    Dtype::F64,
                    family,
                    Case {
                        m: 8,
                        n: 8,
                        k: None,
                        batch: 1,
                    },
                    order,
                )
            };
            let error = match cell(Order::C) {
                Ok(_) => panic!("{family}: a C-order LAPACK driver cell must be a skip"),
                Err(error) => error,
            };
            assert!(
                error.contains("column-major") && error.contains("c order"),
                "{family}: the skip must name the reason, got {error:?}"
            );
            cell(Order::F).unwrap_or_else(|e| panic!("{family} in f order: {e}"));
        }
        for family in BLAS_FAMILIES {
            for order in [Order::C, Order::F] {
                crate::ops_for(
                    &row,
                    Dtype::F64,
                    family,
                    Case {
                        m: 8,
                        n: 8,
                        k: (*family == "gemm").then_some(8),
                        batch: 1,
                    },
                    order,
                )
                .unwrap_or_else(|e| panic!("{family} {}: {e}", order.label()));
            }
        }
    }

    /// **`full_piv_lu`'s vendor route is `?getc2`: square only, and a different algorithm.**
    /// A non-square cell is an explicit skip with the reason in it (the faer rows take any shape,
    /// so the cell is not silently left without its vendor row), and the route difference -- the
    /// unblocked `?getc2` against the blocked `lu_in_place` -- is declared where `fbench info`
    /// prints it for the run's `binary-info.txt`.
    #[test]
    fn full_piv_lu_vendor_route_is_square_getc2() {
        let _budget = hold_budget();
        if vendor::NAME == "none" {
            assert!(crate::lapack::ROUTE_DIFFERENCES.is_empty());
            return;
        }
        let row = crate::lapack::row_name().to_owned();
        for (m, n) in [(16, 8), (8, 16)] {
            let case = Case {
                m,
                n,
                k: None,
                batch: 1,
            };
            let error = match crate::ops_for(&row, Dtype::F64, "full_piv_lu", case, Order::F) {
                Ok(_) => panic!("full_piv_lu {m}x{n}: a non-square vendor cell must be a skip"),
                Err(error) => error,
            };
            assert!(
                error.contains("?getc2") && error.contains("square only"),
                "the skip must name the reason, got {error:?}"
            );
            // the faer rows still measure the cell
            assert!(crate::ops_for(crate::ROW_COLMAT, Dtype::F64, "full_piv_lu", case, Order::F).is_ok());
        }
        let route = crate::lapack::ROUTE_DIFFERENCES
            .iter()
            .find(|(family, _)| *family == "full_piv_lu")
            .map(|(_, route)| *route)
            .expect("full_piv_lu's route difference is recorded");
        assert!(route.contains("unblocked ?getc2") && route.contains("blocked full_piv_lu"));
    }

    /// **The Sylvester rows honour the same contract as every other family** (`sylvester.rs`): a
    /// check passes on the computed result and rejects a result that was never computed, nothing is
    /// allocated inside a timed `run`, and a vendor row pairs only with colmat notes it can be
    /// divided by. They are tested here, not through `FAMILIES`, because that list drives tests at
    /// `batch: 2` and a non-square shape, which these families (one problem; `continuous_lyapunov`
    /// square) answer with a skip. Where the colmat checkout has no Sylvester API every colmat cell
    /// is a skip and the loop has nothing to time.
    #[test]
    fn sylvester_rows_honour_the_contract() {
        let _budget = hold_budget();
        set_budget(1);
        for row in crate::engine_rows() {
            for &family in crate::sylvester::FAMILIES {
                for dtype in [Dtype::F64, Dtype::C64] {
                    // 24 > 8, the smallest `?trsyl3` tile, so the blocked rows run more than one
                    // tile; the rectangular shape exercises m != n
                    for (m, n) in [(24, 24), (24, 40)] {
                        if family == "continuous_lyapunov" && m != n {
                            continue;
                        }
                        let case = Case { m, n, k: None, batch: 1 };
                        let ops = match crate::ops_for(&row, dtype, family, case, Order::F) {
                            Ok(ops) => ops,
                            // only the documented skips: a real construction failure must fail
                            Err(e) => {
                                let known = [
                                    "no Sylvester API",
                                    "no upstream row",
                                    "no vendor library",
                                    "no vendor row",
                                ];
                                assert!(
                                    known.iter().any(|k| e.contains(k)),
                                    "{row} {family} {} {m}x{n}: unexpected skip: {e}",
                                    dtype.label()
                                );
                                continue;
                            }
                        };
                        for mut op in ops {
                            let what = format!(
                                "{row} {family} {} {m}x{n} [{}]",
                                dtype.label(),
                                op.note
                            );
                            // one identical call first: the packing buffers of the gemm the
                            // blocked path calls grow lazily on a shape's first use, and the
                            // timing loop primes before it times (`colmat-rs`
                            // `tests/sylvester_no_alloc.rs` warms the same way)
                            op.prepare().unwrap();
                            op.run(Token::none()).unwrap();
                            op.prepare().unwrap();
                            let _ = alloc_probe::take();
                            op.run(Token::none()).unwrap();
                            let (allocs, frees) = alloc_probe::take();
                            assert_eq!((allocs, frees), (0, 0), "{what}: allocates inside the run");
                            op.check().unwrap_or_else(|e| panic!("{what}: {e}"));
                            let mut op = op.without_run();
                            op.prepare().unwrap();
                            op.run(Token::none()).unwrap();
                            assert!(
                                !matches!(catch_unwind(AssertUnwindSafe(|| op.check())), Ok(Ok(()))),
                                "{what}: checked a result that was never computed"
                            );
                        }
                    }
                }
            }
        }
    }

    /// The vendor `trsyl` rows are a subset of the colmat rows' notes (`unblocked`, `blocked`), the
    /// colmat row alone carries `auto`, and the drivers carry one unlabelled row on both sides.
    #[test]
    fn sylvester_notes_pair() {
        let _budget = hold_budget();
        set_budget(1);
        let case = Case { m: 16, n: 16, k: None, batch: 1 };
        let notes = |row: &str, family: &str| -> Option<Vec<String>> {
            crate::ops_for(row, Dtype::F64, family, case, Order::F)
                .ok()
                .map(|ops| ops.into_iter().map(|op| op.note).collect())
        };
        if let Some(colmat) = notes(crate::ROW_COLMAT, "trsyl") {
            assert_eq!(colmat, ["unblocked", "blocked", "auto"]);
        }
        if vendor::NAME == "none" {
            return;
        }
        let row = crate::lapack::row_name().to_owned();
        let vendor_notes = notes(&row, "trsyl").expect("the vendor has a ?trsyl row");
        assert_eq!(vendor_notes[0], "unblocked");
        for note in &vendor_notes {
            assert!(["unblocked", "blocked"].contains(&note.as_str()), "{note}");
        }
        assert_eq!(
            vendor_notes.contains(&"blocked".to_owned()),
            crate::sylvester_vendor::HAS_TRSYL3
        );
        for family in ["sylvester", "continuous_lyapunov"] {
            assert_eq!(notes(&row, family).unwrap(), [""], "{family}");
            if let Some(colmat) = notes(crate::ROW_COLMAT, family) {
                assert_eq!(colmat, [""], "{family}");
            }
        }
        assert!(notes(&row, "trsyl_block").is_none(), "the vendor has no tile-size knob");
    }

    /// **`vendor_workspace` is filled exactly on the vendor `?trsyl3` cells.** Every op of every
    /// row and every family the harness knows carries an empty workspace, except the vendor `trsyl`
    /// op with the note `blocked`: that one carries what `?trsyl3`'s `LDSWORK = -1` query returned
    /// (`ldswork`, the `swork` column count, and for `dtrsyl3` the `iwork` length). The note stays
    /// `blocked` verbatim, so the pair with colmat's `blocked` row survives (`sylvester_notes_pair`).
    /// Where the vendor binds `?trsyl3`, the test also requires that it saw such a cell, so a later
    /// row cannot drop the value and still pass here.
    #[test]
    fn vendor_workspace_only_on_vendor_trsyl3() {
        let _budget = hold_budget();
        set_budget(1);
        let vendor_row = crate::lapack::row_name().to_owned();
        let mut trsyl3_cells = 0;
        for row in crate::engine_rows() {
            for &family in crate::ALL_FAMILIES {
                for dtype in [Dtype::F64, Dtype::C64] {
                    for (m, n) in [(24, 24), (24, 40)] {
                        let case = Case {
                            m,
                            n,
                            k: None,
                            batch: 1,
                        };
                        let Ok(ops) = crate::ops_for(&row, dtype, family, case, Order::F) else {
                            continue;
                        };
                        for op in ops {
                            let what =
                                format!("{row} {family} {} {m}x{n} [{}]", dtype.label(), op.note);
                            let is_trsyl3 =
                                row == vendor_row && family == "trsyl" && op.note == "blocked";
                            if !is_trsyl3 {
                                assert!(
                                    op.workspace.is_empty(),
                                    "{what}: carries a workspace {:?}",
                                    op.workspace
                                );
                                continue;
                            }
                            trsyl3_cells += 1;
                            let fields: Vec<(&str, usize)> = op
                                .workspace
                                .split(';')
                                .map(|kv| {
                                    let (k, v) = kv
                                        .split_once('=')
                                        .unwrap_or_else(|| panic!("{what}: {kv:?}"));
                                    (
                                        k,
                                        v.parse().unwrap_or_else(|e| panic!("{what}: {kv:?}: {e}")),
                                    )
                                })
                                .collect();
                            let keys: Vec<&str> = fields.iter().map(|(k, _)| *k).collect();
                            let expected: &[&str] = if dtype == Dtype::F64 {
                                &["ldswork", "swork_cols", "iwork"]
                            } else {
                                &["ldswork", "swork_cols"]
                            };
                            assert_eq!(keys, expected, "{what}: {:?}", op.workspace);
                            assert!(
                                fields.iter().all(|(_, v)| *v >= 1),
                                "{what}: {:?}",
                                op.workspace
                            );
                        }
                    }
                }
            }
        }
        if vendor::NAME != "none" && crate::sylvester_vendor::HAS_TRSYL3 {
            // two dtypes x two shapes of the one `blocked` vendor op
            assert_eq!(
                trsyl3_cells, 4,
                "the vendor ?trsyl3 cells lost their workspace record"
            );
        } else {
            assert_eq!(trsyl3_cells, 0);
        }
    }

    /// **The page divides like with like.** The joined page's cell key includes the `note`
    /// (`KEY` in `scripts/gen_comparison.py`), so the note is what decides whether two rows are put
    /// in one ratio. Two rules follow and are checked here:
    ///
    /// * a faer row that times two routes emits the owning one as `api-inclusive` and the
    ///   allocation-free one with an EMPTY note, so the vendor row (empty note) can only pair with
    ///   the allocation-free route -- in-place with in-place, never owning with in-place;
    /// * a vendor route carries exactly the notes of the colmat row's allocation-free ops (the
    ///   empty note, or `block(..)`/`sequence(..)` for `householder_apply`), in the same order, so
    ///   it pairs with the in-place route and never lands in the API-cost row. A route
    ///   difference is not written into the note -- that would unpair the cell -- but into
    ///   `lapack::ROUTE_DIFFERENCES`.
    #[test]
    fn notes_pair_the_same_contract() {
        let _budget = hold_budget();
        let case = Case {
            m: 8,
            n: 8,
            k: None,
            batch: 1,
        };
        for row in [crate::ROW_COLMAT, crate::ROW_FAER] {
            for family in TWO_ROUTE_FAMILIES {
                let ops = crate::ops_for(row, Dtype::F64, family, case, Order::F).unwrap();
                assert_eq!(ops.len(), 2, "{row} {family} must time both routes");
                assert_eq!(
                    ops[0].note, "api-inclusive",
                    "{row} {family}: the owning route is the labelled API-cost row"
                );
                assert_eq!(
                    ops[1].note, "",
                    "{row} {family}: the allocation-free route is the primary row"
                );
            }
        }
        if vendor::NAME == "none" {
            return;
        }
        let row = crate::lapack::row_name().to_owned();
        for &family in FAMILIES {
            let case = Case {
                m: 8,
                n: 8,
                k: if family == "gemm" { Some(8) } else { None },
                batch: 1,
            };
            let vendor: Vec<String> = crate::ops_for(&row, Dtype::F64, family, case, Order::F)
                .unwrap_or_else(|e| panic!("{family}: every family has a vendor route: {e}"))
                .into_iter()
                .map(|op| op.note)
                .collect();
            let colmat: Vec<String> =
                crate::ops_for(crate::ROW_COLMAT, Dtype::F64, family, case, Order::F)
                    .unwrap()
                    .into_iter()
                    .map(|op| op.note)
                    .filter(|note| note != "api-inclusive")
                    .collect();
            assert_eq!(
                vendor, colmat,
                "{family}: a vendor route pairs with the colmat row's allocation-free ops"
            );
        }
    }
    /// `triangular_matmul` has no vendor route (no BLAS call forms a triangular part of a general
    /// product), so it is not in `FAMILIES`; the colmat and faer rows time it, and the vendor row
    /// is a skip with a reason. The upstream faer row skips c64 too: its result is wrong on hosts
    /// without AVX-512 (colmat-benchmark#219). The check rejects a result nothing wrote, and every
    /// failure names its case.
    #[test]
    fn triangular_matmul_is_a_colmat_and_faer_family() {
        let _budget = hold_budget();
        backend::fork::set_threads(1);
        backend::upstream::set_threads(1);
        for row in crate::engine_rows() {
            for dtype in [Dtype::F64, Dtype::C64] {
                for order in [Order::C, Order::F] {
                    for n in [3, 16] {
                        let case = Case { m: n, n, k: None, batch: 2 };
                        let at = format!("{row} {dtype:?} {order:?} n={n} batch=2");
                        let result = crate::ops_for(&row, dtype, "triangular_matmul", case, order);
                        let measured = row == crate::ROW_COLMAT || (row == crate::ROW_FAER && dtype != Dtype::C64);
                        if measured {
                            let mut ops = result.unwrap_or_else(|e| panic!("{at}: no route: {e}"));
                            assert_eq!(ops.len(), 1, "{at}");
                            let mut op = ops.remove(0);
                            op.prepare().unwrap();
                            op.run(crate::op::Token::none()).unwrap();
                            op.check().unwrap_or_else(|e| panic!("{at}: {e}"));
                            let mut op = op.without_run();
                            op.prepare().unwrap();
                            op.run(crate::op::Token::none()).unwrap();
                            assert!(op.check().is_err(), "{at}: a missing execution passed");
                        } else {
                            assert!(result.is_err(), "{at}: this row must skip triangular_matmul");
                        }
                    }
                }
            }
        }
    }

    /// `polar_qdwh` is colmat-only (no LAPACK routine, no upstream faer 0.24 route), emits both
    /// `cond=well` and `cond=ill`, runs allocation-free on column-major inputs, rejects wide
    /// (`m < n`) inputs, and rejects missing execution. `polar_svd`, `ql`, `rq`, `lq`, `qp3` also
    /// verify on rectangular tall (`16x8`) shapes across every arm that implements them.
    #[test]
    fn polar_qdwh_and_rectangular_ql_rq_lq_qp3_contract() {
        let _budget = hold_budget();
        backend::fork::set_threads(1);
        backend::upstream::set_threads(1);
        if vendor::NAME != "none" {
            vendor::set_threads(1).unwrap();
        }
        for row in crate::engine_rows() {
            for dtype in [Dtype::F64, Dtype::C64] {
                for order in [Order::C, Order::F] {
                    // `polar_qdwh`: colmat-only, well + ill conditioned, square and tall.
                    for (m, n) in [(8, 8), (16, 8)] {
                        let case = Case { m, n, k: None, batch: 2 };
                        let at = format!("{row} polar_qdwh {dtype:?} {order:?} {m}x{n}");
                        let res = crate::ops_for(&row, dtype, "polar_qdwh", case, order);
                        if row == crate::ROW_COLMAT {
                            let ops = res.unwrap_or_else(|e| panic!("{at}: {e}"));
                            let notes: Vec<&str> = ops.iter().map(|o| o.note.as_str()).collect();
                            assert_eq!(notes, ["cond=well", "cond=ill"], "{at}");
                            for mut op in ops {
                                op.prepare().unwrap();
                                if order == Order::F {
                                    let _ = alloc_probe::take();
                                    op.run(Token::none()).unwrap();
                                    let (allocs, frees) = alloc_probe::take();
                                    assert_eq!((allocs, frees), (0, 0), "{at} {}: alloc inside run", op.note);
                                } else {
                                    op.run(Token::none()).unwrap();
                                }
                                op.check().unwrap_or_else(|e| panic!("{at} {}: {e}", op.note));
                                let mut no_run = op.without_run();
                                no_run.prepare().unwrap();
                                no_run.run(Token::none()).unwrap();
                                assert!(no_run.check().is_err(), "{at}: without_run passed");
                            }
                        } else {
                            assert!(res.is_err(), "{at}: non-colmat row must skip polar_qdwh");
                        }
                    }
                    // Both polar workloads reject wide (m < n) inputs on every arm.
                    let wide = Case { m: 8, n: 16, k: None, batch: 1 };
                    for family in ["polar_svd", "polar_qdwh"] {
                        assert!(
                            crate::ops_for(&row, dtype, family, wide, order).is_err(),
                            "{row} {family} {dtype:?} {order:?} 8x16 must skip"
                        );
                    }
                    // Tall (16x8) shapes for ql, rq, lq, qp3, polar_svd.
                    let tall = Case { m: 16, n: 8, k: None, batch: 1 };
                    for family in ["ql", "rq", "lq", "qp3", "polar_svd"] {
                        let at = format!("{row} {family} {dtype:?} {order:?} 16x8");
                        let res = crate::ops_for(&row, dtype, family, tall, order);
                        let expected_ok = if row == crate::ROW_COLMAT {
                            true
                        } else if row == crate::ROW_FAER {
                            family == "qp3"
                        } else {
                            order == Order::F
                        };
                        if expected_ok {
                            let ops = res.unwrap_or_else(|e| panic!("{at}: {e}"));
                            for mut op in ops {
                                op.prepare().unwrap();
                                op.run(Token::none()).unwrap();
                                op.check().unwrap_or_else(|e| panic!("{at} {}: {e}", op.note));
                                let mut no_run = op.without_run();
                                no_run.prepare().unwrap();
                                no_run.run(Token::none()).unwrap();
                                assert!(no_run.check().is_err(), "{at}: without_run passed");
                            }
                        } else {
                            assert!(res.is_err(), "{at}: expected skip");
                        }
                    }
                }
            }
        }
    }
}
