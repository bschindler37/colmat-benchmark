//! The vendor rows of the Sylvester suite (`sylvester.rs` names the families).
//!
//! * `trsyl`: `?trsyl` as the `unblocked` row and, where the linked library has it, `?trsyl3` as the
//!   `blocked` row. Both overwrite `C` in place, as colmat's kernel does; `prepare` restores `C`
//!   outside the clock, the way the in-place `?getrf` rows are restored.
//! * `sylvester`: the SciPy recipe, `scipy.linalg.solve_sylvester`: `?gees` on `A`, `?gees` on `B^H`,
//!   `F = U^H C V` (two `?gemm`), `?trsyl` with `trana = 'N'`, `tranb = 'T'`/`'C'`, then
//!   `X = U Y V^H` (two `?gemm`). The formation of `B^H` and the copies the `?gees` calls
//!   overwrite are inside the clock: they are part of the recipe, and colmat's driver copies its
//!   inputs inside its own call.
//! * `continuous_lyapunov`: the SciPy recipe, `scipy.linalg.solve_continuous_lyapunov`: one `?gees`,
//!   `F = U^H Q U`, `?trsyl` with `tranb = 'T'`/`'C'`, `X = U Y U^H`. One Schur decomposition, as
//!   colmat's driver does.
//!
//! The recipes call `?trsyl`, not `?trsyl3`, because that is what SciPy calls; colmat's drivers use
//! the library default (`TrsylMethod::Auto`). The difference is a route difference and is recorded
//! (`lapack::ROUTE_DIFFERENCES`, printed by `fbench info`), not written into the row's note.
//!
//! Every call goes through the `_work` entry point with a workspace sized once at construction, so
//! nothing is allocated inside the clock (`op.rs`, `no_row_allocates_inside_run`). `?trsyl3` falls
//! back to `?trsyl` *silently* when it is handed too little `iwork` or `swork`, which would put an
//! unblocked number in the `blocked` row; the workspace is therefore the one the routine's own
//! query returns (`liwork = -1`), never a size derived here.
//!
//! **Binding:** `LAPACKE_ztrsyl3_work` is bound without `iwork`/`liwork`, `LAPACKE_dtrsyl3_work` with
//! them. This matches the reference `LAPACKE/include/lapacke.h` of LAPACK v3.11.0 and v3.12.0
//! (confirmed by the maintainer on colmat-benchmark#175). What stays open is the library the
//! recording host links: whether it exports both symbols (the `vendor-trsyl3` probe and
//! `binding.trsyl3` answer that) and, for MKL and AOCL, whether their own headers agree with the
//! reference. No c64 `blocked` vendor number is believed until that is confirmed on the arm that records.
//!
//! `?trsyl3` is bound only when the harness is built with `vendor-trsyl3`
//! (`scripts/build_for_faer_rev.sh` probes the vendor library for `LAPACKE_dtrsyl3_work`): a missing
//! symbol breaks the link of the whole binary, not one cell, so it cannot be left to a run-time
//! skip. Without it the vendor `trsyl` family carries the `unblocked` row only and the `blocked`
//! cell is absent for that arm.

#[cfg(any(feature = "link-mkl", feature = "link-openblas", feature = "link-aocl"))]
mod imp {
    use crate::op::{op_from, Op};
    use crate::shared::*;
    use crate::sylvester::*;
    use core::ffi::{c_char, c_void};
    use num_complex::Complex64;

    const COL_MAJOR: i32 = 102;
    const NO_TRANS: i32 = 111;
    const CONJ_TRANS: i32 = 113;
    const TRANS_N: c_char = b'N' as c_char;
    const JOB_V: c_char = b'V' as c_char;
    const SORT_N: c_char = b'N' as c_char;

    unsafe extern "C" {
        fn cblas_dgemm(
            layout: i32,
            transa: i32,
            transb: i32,
            m: i32,
            n: i32,
            k: i32,
            alpha: f64,
            a: *const f64,
            lda: i32,
            b: *const f64,
            ldb: i32,
            beta: f64,
            c: *mut f64,
            ldc: i32,
        );
        fn cblas_zgemm(
            layout: i32,
            transa: i32,
            transb: i32,
            m: i32,
            n: i32,
            k: i32,
            alpha: *const c_void,
            a: *const c_void,
            lda: i32,
            b: *const c_void,
            ldb: i32,
            beta: *const c_void,
            c: *mut c_void,
            ldc: i32,
        );
        fn LAPACKE_dtrsyl_work(
            layout: i32,
            trana: c_char,
            tranb: c_char,
            isgn: i32,
            m: i32,
            n: i32,
            a: *const f64,
            lda: i32,
            b: *const f64,
            ldb: i32,
            c: *mut f64,
            ldc: i32,
            scale: *mut f64,
        ) -> i32;
        fn LAPACKE_ztrsyl_work(
            layout: i32,
            trana: c_char,
            tranb: c_char,
            isgn: i32,
            m: i32,
            n: i32,
            a: *const c_void,
            lda: i32,
            b: *const c_void,
            ldb: i32,
            c: *mut c_void,
            ldc: i32,
            scale: *mut f64,
        ) -> i32;
        #[cfg(feature = "vendor-trsyl3")]
        fn LAPACKE_dtrsyl3_work(
            layout: i32,
            trana: c_char,
            tranb: c_char,
            isgn: i32,
            m: i32,
            n: i32,
            a: *const f64,
            lda: i32,
            b: *const f64,
            ldb: i32,
            c: *mut f64,
            ldc: i32,
            scale: *mut f64,
            iwork: *mut i32,
            liwork: i32,
            swork: *mut f64,
            ldswork: i32,
        ) -> i32;
        #[cfg(feature = "vendor-trsyl3")]
        fn LAPACKE_ztrsyl3_work(
            layout: i32,
            trana: c_char,
            tranb: c_char,
            isgn: i32,
            m: i32,
            n: i32,
            a: *const c_void,
            lda: i32,
            b: *const c_void,
            ldb: i32,
            c: *mut c_void,
            ldc: i32,
            scale: *mut f64,
            swork: *mut f64,
            ldswork: i32,
        ) -> i32;
        fn LAPACKE_dgees_work(
            layout: i32,
            jobvs: c_char,
            sort: c_char,
            select: Option<unsafe extern "C" fn(*const f64, *const f64) -> i32>,
            n: i32,
            a: *mut f64,
            lda: i32,
            sdim: *mut i32,
            wr: *mut f64,
            wi: *mut f64,
            vs: *mut f64,
            ldvs: i32,
            work: *mut f64,
            lwork: i32,
            bwork: *mut i32,
        ) -> i32;
        fn LAPACKE_zgees_work(
            layout: i32,
            jobvs: c_char,
            sort: c_char,
            select: Option<unsafe extern "C" fn(*const c_void) -> i32>,
            n: i32,
            a: *mut c_void,
            lda: i32,
            sdim: *mut i32,
            w: *mut c_void,
            vs: *mut c_void,
            ldvs: i32,
            work: *mut c_void,
            lwork: i32,
            rwork: *mut f64,
            bwork: *mut i32,
        ) -> i32;
    }

    /// The `?trsyl3` workspace its own `LDSWORK = -1` query returns for one `(m, n)`.
    #[cfg(feature = "vendor-trsyl3")]
    struct Trsyl3Work {
        /// `IWORK` length (`dtrsyl3` only; `ztrsyl3` has no `IWORK`)
        iwork: Option<usize>,
        /// leading dimension of `SWORK`
        ldswork: i32,
        /// column count of `SWORK`
        cols: usize,
    }

    #[cfg(feature = "vendor-trsyl3")]
    impl Trsyl3Work {
        fn swork_len(&self) -> usize {
            self.ldswork as usize * self.cols
        }
        /// The CSV's `vendor_workspace` value: the query's numbers as returned, so a reader can see
        /// the vendor's tile counts (and from them its `NB`) without inferring them.
        fn describe(&self) -> String {
            match self.iwork {
                Some(iwork) => format!(
                    "ldswork={};swork_cols={};iwork={iwork}",
                    self.ldswork, self.cols
                ),
                None => format!("ldswork={};swork_cols={}", self.ldswork, self.cols),
            }
        }
    }

    trait Vend: Scalar {
        /// `tranb` of the SciPy recipes: `'T'` (real) or `'C'` (complex)
        const TRAN: c_char;

        #[allow(clippy::too_many_arguments)]
        fn gemm(
            ta: i32,
            tb: i32,
            m: usize,
            n: usize,
            k: usize,
            a: &[Self],
            lda: usize,
            b: &[Self],
            ldb: usize,
            c: &mut [Self],
            ldc: usize,
        );
        #[allow(clippy::too_many_arguments)]
        fn trsyl(
            trana: c_char,
            tranb: c_char,
            m: usize,
            n: usize,
            a: &[Self],
            b: &[Self],
            c: &mut [Self],
            scale: &mut f64,
        ) -> i32;
        #[cfg(feature = "vendor-trsyl3")]
        #[allow(clippy::too_many_arguments)]
        fn trsyl3(
            m: usize,
            n: usize,
            a: &[Self],
            b: &[Self],
            c: &mut [Self],
            scale: &mut f64,
            iwork: &mut [i32],
            swork: &mut [f64],
            ldswork: i32,
        ) -> i32;
        /// `(iwork, ldswork, swork)` sizes from the routine's own workspace query
        #[cfg(feature = "vendor-trsyl3")]
        fn trsyl3_query(m: usize, n: usize) -> Result<Trsyl3Work, String>;
        /// the optimal `lwork` of `?gees` for an `n x n` matrix (`jobvs = 'V'`, no sorting)
        fn gees_lwork(n: usize) -> Result<usize, String>;
        /// Schur decomposition in place: `a` becomes `T`, `vs` the Schur vectors. `ev` holds
        /// `2n` scalars (real: `wr` then `wi`; complex: `w`), `rwork` `n` reals.
        #[allow(clippy::too_many_arguments)]
        fn gees(
            n: usize,
            a: &mut [Self],
            vs: &mut [Self],
            ev: &mut [Self],
            work: &mut [Self],
            rwork: &mut [f64],
            bwork: &mut [i32],
        ) -> i32;
    }

    impl Vend for f64 {
        const TRAN: c_char = b'T' as c_char;

        fn gemm(
            ta: i32,
            tb: i32,
            m: usize,
            n: usize,
            k: usize,
            a: &[f64],
            lda: usize,
            b: &[f64],
            ldb: usize,
            c: &mut [f64],
            ldc: usize,
        ) {
            // SAFETY: the operands are column-major buffers of the stated shapes and leading
            // dimensions, owned by the caller for the call.
            unsafe {
                cblas_dgemm(
                    COL_MAJOR,
                    ta,
                    tb,
                    m as i32,
                    n as i32,
                    k as i32,
                    1.0,
                    a.as_ptr(),
                    lda as i32,
                    b.as_ptr(),
                    ldb as i32,
                    0.0,
                    c.as_mut_ptr(),
                    ldc as i32,
                )
            }
        }
        fn trsyl(
            trana: c_char,
            tranb: c_char,
            m: usize,
            n: usize,
            a: &[f64],
            b: &[f64],
            c: &mut [f64],
            scale: &mut f64,
        ) -> i32 {
            // SAFETY: `a` is `m x m`, `b` `n x n`, `c` `m x n`, all column-major and dense.
            unsafe {
                LAPACKE_dtrsyl_work(
                    COL_MAJOR,
                    trana,
                    tranb,
                    1,
                    m as i32,
                    n as i32,
                    a.as_ptr(),
                    m.max(1) as i32,
                    b.as_ptr(),
                    n.max(1) as i32,
                    c.as_mut_ptr(),
                    m.max(1) as i32,
                    scale,
                )
            }
        }
        #[cfg(feature = "vendor-trsyl3")]
        fn trsyl3(
            m: usize,
            n: usize,
            a: &[f64],
            b: &[f64],
            c: &mut [f64],
            scale: &mut f64,
            iwork: &mut [i32],
            swork: &mut [f64],
            ldswork: i32,
        ) -> i32 {
            // SAFETY: as `trsyl`, with the workspace the routine's own query sized.
            unsafe {
                LAPACKE_dtrsyl3_work(
                    COL_MAJOR,
                    TRANS_N,
                    TRANS_N,
                    1,
                    m as i32,
                    n as i32,
                    a.as_ptr(),
                    m.max(1) as i32,
                    b.as_ptr(),
                    n.max(1) as i32,
                    c.as_mut_ptr(),
                    m.max(1) as i32,
                    scale,
                    iwork.as_mut_ptr(),
                    iwork.len() as i32,
                    swork.as_mut_ptr(),
                    ldswork,
                )
            }
        }
        #[cfg(feature = "vendor-trsyl3")]
        fn trsyl3_query(m: usize, n: usize) -> Result<Trsyl3Work, String> {
            let (mut iw, mut sw, mut scale) = ([0i32; 2], [0.0f64; 2], 0.0f64);
            let (a, b, mut c) = ([0.0f64; 1], [0.0f64; 1], [0.0f64; 1]);
            // SAFETY: a workspace query reads and writes only `iwork[0]` and `swork[0..2]`.
            let info = unsafe {
                LAPACKE_dtrsyl3_work(
                    COL_MAJOR,
                    TRANS_N,
                    TRANS_N,
                    1,
                    m as i32,
                    n as i32,
                    a.as_ptr(),
                    m.max(1) as i32,
                    b.as_ptr(),
                    n.max(1) as i32,
                    c.as_mut_ptr(),
                    m.max(1) as i32,
                    &mut scale,
                    iw.as_mut_ptr(),
                    -1,
                    sw.as_mut_ptr(),
                    -1,
                )
            };
            trsyl3_dims(info, Some(iw[0]), sw[0], sw[1])
        }
        fn gees_lwork(n: usize) -> Result<usize, String> {
            let (mut a, mut vs, mut wr, mut wi) = ([0.0f64; 1], [0.0f64; 1], [0.0f64; 1], [0.0f64; 1]);
            let (mut work, mut sdim, mut bwork) = ([0.0f64; 1], 0i32, [0i32; 1]);
            // SAFETY: a workspace query (`lwork = -1`) writes only `work[0]`.
            let info = unsafe {
                LAPACKE_dgees_work(
                    COL_MAJOR,
                    JOB_V,
                    SORT_N,
                    None,
                    n as i32,
                    a.as_mut_ptr(),
                    n.max(1) as i32,
                    &mut sdim,
                    wr.as_mut_ptr(),
                    wi.as_mut_ptr(),
                    vs.as_mut_ptr(),
                    n.max(1) as i32,
                    work.as_mut_ptr(),
                    -1,
                    bwork.as_mut_ptr(),
                )
            };
            if info != 0 || !(work[0] >= 1.0) {
                return Err(format!("dgees workspace query returned info {info}, lwork {}", work[0]));
            }
            Ok(work[0] as usize)
        }
        fn gees(
            n: usize,
            a: &mut [f64],
            vs: &mut [f64],
            ev: &mut [f64],
            work: &mut [f64],
            _rwork: &mut [f64],
            bwork: &mut [i32],
        ) -> i32 {
            let mut sdim = 0i32;
            let (wr, wi) = ev.split_at_mut(n);
            // SAFETY: `a` is `n x n`, `vs` `n x n`, `wr`/`wi` hold `n` reals each, `work` is the
            // size the query returned.
            unsafe {
                LAPACKE_dgees_work(
                    COL_MAJOR,
                    JOB_V,
                    SORT_N,
                    None,
                    n as i32,
                    a.as_mut_ptr(),
                    n.max(1) as i32,
                    &mut sdim,
                    wr.as_mut_ptr(),
                    wi.as_mut_ptr(),
                    vs.as_mut_ptr(),
                    n.max(1) as i32,
                    work.as_mut_ptr(),
                    work.len() as i32,
                    bwork.as_mut_ptr(),
                )
            }
        }
    }

    impl Vend for Complex64 {
        const TRAN: c_char = b'C' as c_char;

        fn gemm(
            ta: i32,
            tb: i32,
            m: usize,
            n: usize,
            k: usize,
            a: &[Complex64],
            lda: usize,
            b: &[Complex64],
            ldb: usize,
            c: &mut [Complex64],
            ldc: usize,
        ) {
            let (alpha, beta) = (Complex64::new(1.0, 0.0), Complex64::new(0.0, 0.0));
            // SAFETY: as the real `gemm`; `Complex64` is the flat `{re, im}` pair CBLAS takes.
            unsafe {
                cblas_zgemm(
                    COL_MAJOR,
                    ta,
                    tb,
                    m as i32,
                    n as i32,
                    k as i32,
                    &alpha as *const _ as *const c_void,
                    a.as_ptr() as *const c_void,
                    lda as i32,
                    b.as_ptr() as *const c_void,
                    ldb as i32,
                    &beta as *const _ as *const c_void,
                    c.as_mut_ptr() as *mut c_void,
                    ldc as i32,
                )
            }
        }
        fn trsyl(
            trana: c_char,
            tranb: c_char,
            m: usize,
            n: usize,
            a: &[Complex64],
            b: &[Complex64],
            c: &mut [Complex64],
            scale: &mut f64,
        ) -> i32 {
            // SAFETY: as the real `trsyl`.
            unsafe {
                LAPACKE_ztrsyl_work(
                    COL_MAJOR,
                    trana,
                    tranb,
                    1,
                    m as i32,
                    n as i32,
                    a.as_ptr() as *const c_void,
                    m.max(1) as i32,
                    b.as_ptr() as *const c_void,
                    n.max(1) as i32,
                    c.as_mut_ptr() as *mut c_void,
                    m.max(1) as i32,
                    scale,
                )
            }
        }
        #[cfg(feature = "vendor-trsyl3")]
        fn trsyl3(
            m: usize,
            n: usize,
            a: &[Complex64],
            b: &[Complex64],
            c: &mut [Complex64],
            scale: &mut f64,
            iwork: &mut [i32],
            swork: &mut [f64],
            ldswork: i32,
        ) -> i32 {
            // SAFETY: as the real `trsyl3`. ZTRSYL3 has no IWORK (Accelerate's lapack.h; colmat-rs's 3.12.0 source), so the
            // complex binding takes `swork` right after `scale`; `iwork` is unused.
            let _ = &iwork;
            unsafe {
                LAPACKE_ztrsyl3_work(
                    COL_MAJOR,
                    TRANS_N,
                    TRANS_N,
                    1,
                    m as i32,
                    n as i32,
                    a.as_ptr() as *const c_void,
                    m.max(1) as i32,
                    b.as_ptr() as *const c_void,
                    n.max(1) as i32,
                    c.as_mut_ptr() as *mut c_void,
                    m.max(1) as i32,
                    scale,
                    swork.as_mut_ptr(),
                    ldswork,
                )
            }
        }
        #[cfg(feature = "vendor-trsyl3")]
        fn trsyl3_query(m: usize, n: usize) -> Result<Trsyl3Work, String> {
            let (mut iw, mut sw, mut scale) = ([0i32; 2], [0.0f64; 2], 0.0f64);
            let (a, b, mut c) = ([Complex64::new(0.0, 0.0); 1], [Complex64::new(0.0, 0.0); 1], [Complex64::new(0.0, 0.0); 1]);
            // SAFETY: a workspace query reads and writes only `iwork[0]` and `swork[0..2]`.
            let info = unsafe {
                LAPACKE_ztrsyl3_work(
                    COL_MAJOR,
                    TRANS_N,
                    TRANS_N,
                    1,
                    m as i32,
                    n as i32,
                    a.as_ptr() as *const c_void,
                    m.max(1) as i32,
                    b.as_ptr() as *const c_void,
                    n.max(1) as i32,
                    c.as_mut_ptr() as *mut c_void,
                    m.max(1) as i32,
                    &mut scale,
                    sw.as_mut_ptr(),
                    -1,
                )
            };
            // no IWORK in the complex routine, so none is recorded either
            trsyl3_dims(info, None, sw[0], sw[1])
        }
        fn gees_lwork(n: usize) -> Result<usize, String> {
            let z = Complex64::new(0.0, 0.0);
            let (mut a, mut vs, mut w, mut work) = ([z; 1], [z; 1], [z; 1], [z; 1]);
            let (mut rwork, mut sdim, mut bwork) = ([0.0f64; 1], 0i32, [0i32; 1]);
            // SAFETY: a workspace query (`lwork = -1`) writes only `work[0]`.
            let info = unsafe {
                LAPACKE_zgees_work(
                    COL_MAJOR,
                    JOB_V,
                    SORT_N,
                    None,
                    n as i32,
                    a.as_mut_ptr() as *mut c_void,
                    n.max(1) as i32,
                    &mut sdim,
                    w.as_mut_ptr() as *mut c_void,
                    vs.as_mut_ptr() as *mut c_void,
                    n.max(1) as i32,
                    work.as_mut_ptr() as *mut c_void,
                    -1,
                    rwork.as_mut_ptr(),
                    bwork.as_mut_ptr(),
                )
            };
            if info != 0 || !(work[0].re >= 1.0) {
                return Err(format!("zgees workspace query returned info {info}, lwork {}", work[0].re));
            }
            Ok(work[0].re as usize)
        }
        fn gees(
            n: usize,
            a: &mut [Complex64],
            vs: &mut [Complex64],
            ev: &mut [Complex64],
            work: &mut [Complex64],
            rwork: &mut [f64],
            bwork: &mut [i32],
        ) -> i32 {
            let mut sdim = 0i32;
            // SAFETY: as the real `gees`; `ev` holds `n` eigenvalues, `rwork` `n` reals.
            unsafe {
                LAPACKE_zgees_work(
                    COL_MAJOR,
                    JOB_V,
                    SORT_N,
                    None,
                    n as i32,
                    a.as_mut_ptr() as *mut c_void,
                    n.max(1) as i32,
                    &mut sdim,
                    ev.as_mut_ptr() as *mut c_void,
                    vs.as_mut_ptr() as *mut c_void,
                    n.max(1) as i32,
                    work.as_mut_ptr() as *mut c_void,
                    work.len() as i32,
                    rwork.as_mut_ptr(),
                    bwork.as_mut_ptr(),
                )
            }
        }
    }

    /// What `?trsyl3`'s workspace query returned: `iwork[0]` is the length of `iwork`, `swork[0]`
    /// the leading dimension and `swork[1]` the number of columns of `swork`.
    #[cfg(feature = "vendor-trsyl3")]
    fn trsyl3_dims(
        info: i32,
        liwork: Option<i32>,
        ldswork: f64,
        cols: f64,
    ) -> Result<Trsyl3Work, String> {
        if info != 0 || liwork.is_some_and(|n| n < 1) || !(ldswork >= 1.0) || !(cols >= 1.0) {
            return Err(format!(
                "?trsyl3 workspace query returned info {info}, liwork {liwork:?}, ldswork {ldswork}, \
                 columns {cols}"
            ));
        }
        Ok(Trsyl3Work {
            iwork: liwork.map(|n| n as usize),
            ldswork: ldswork as i32,
            cols: cols as usize,
        })
    }

    pub fn ops(dtype: Dtype, family: &str, case: Case) -> Result<Vec<Op>, String> {
        match dtype {
            Dtype::F64 => ops_typed::<f64>(family, case),
            Dtype::C64 => ops_typed::<Complex64>(family, case),
            _ => Err("f64 and c64 only".to_owned()),
        }
    }

    fn ops_typed<T: Vend>(family: &str, case: Case) -> Result<Vec<Op>, String> {
        let (m, n) = (case.m, case.n);
        match family {
            KERNEL => {
                #[allow(unused_mut)]
                let mut ops = vec![kernel_op::<T>(m, n, false)?];
                #[cfg(feature = "vendor-trsyl3")]
                ops.push(kernel_op::<T>(m, n, true)?);
                Ok(ops)
            }
            KERNEL_BLOCK => Err("trsyl_block sweeps colmat's ?trsyl3 tile size; the tile size of \
                                 the vendor's ?trsyl3 is not a caller parameter (ILAENV), so \
                                 there is no vendor row"
                .to_owned()),
            DRIVER => Ok(vec![driver_op::<T>(m, n)?]),
            LYAPUNOV => Ok(vec![lyapunov_op::<T>(m)?]),
            other => Err(format!("{other} is not a Sylvester family")),
        }
    }

    /// `?trsyl` (note `unblocked`) or `?trsyl3` (note `blocked`) on the shared kernel inputs.
    fn kernel_op<T: Vend>(m: usize, n: usize, blocked: bool) -> Result<Op, String> {
        struct S<T> {
            inp: KernelInputs<T>,
            c: Vec<T>,
            iwork: Vec<i32>,
            swork: Vec<f64>,
            ldswork: i32,
            m: usize,
            n: usize,
            blocked: bool,
            out: Outcome,
        }
        #[cfg(feature = "vendor-trsyl3")]
        let (iwork, ldswork, swork, workspace) = if blocked {
            let w = T::trsyl3_query(m, n)?;
            (
                vec![0i32; w.iwork.unwrap_or(0)],
                w.ldswork,
                vec![0.0f64; w.swork_len()],
                w.describe(),
            )
        } else {
            (Vec::new(), 1, Vec::new(), String::new())
        };
        #[cfg(not(feature = "vendor-trsyl3"))]
        let (iwork, ldswork, swork, workspace) = {
            if blocked {
                return Err("this vendor library has no ?trsyl3 binding in this build".to_owned());
            }
            (Vec::<i32>::new(), 1, Vec::<f64>::new(), String::new())
        };
        let inp = kernel_inputs::<T>(m, n);
        let state = S {
            c: inp.c.clone(),
            inp,
            iwork,
            swork,
            ldswork,
            m,
            n,
            blocked,
            out: Outcome::Unset,
        };
        Ok(op_from(
            state,
            if blocked { "blocked" } else { "unblocked" }.to_owned(),
            |s| {
                s.c.copy_from_slice(&s.inp.c);
                s.out = Outcome::Unset;
                Ok(())
            },
            |s, _tk| {
                let mut scale = 0.0f64;
                let info = if s.blocked {
                    #[cfg(feature = "vendor-trsyl3")]
                    {
                        T::trsyl3(
                            s.m,
                            s.n,
                            &s.inp.a,
                            &s.inp.b,
                            &mut s.c,
                            &mut scale,
                            &mut s.iwork,
                            &mut s.swork,
                            s.ldswork,
                        )
                    }
                    #[cfg(not(feature = "vendor-trsyl3"))]
                    {
                        let _ = (&s.iwork, &s.swork, s.ldswork);
                        return Err("no ?trsyl3 in this build".to_owned());
                    }
                } else {
                    T::trsyl(TRANS_N, TRANS_N, s.m, s.n, &s.inp.a, &s.inp.b, &mut s.c, &mut scale)
                };
                if info != 0 {
                    return Err(format!("?trsyl{} returned {info}", if s.blocked { "3" } else { "" }));
                }
                s.out = Outcome::Kernel { scale, near_common: false };
                Ok(())
            },
            |s| check_kernel::<T>(s.m, s.n, &s.inp, &s.c, s.out),
        )
        .with_workspace(workspace))
    }

    /// The scalars every `?gees` call needs, sized once.
    struct GeesWork<T> {
        work: Vec<T>,
        rwork: Vec<f64>,
        bwork: Vec<i32>,
        ev: Vec<T>,
    }

    fn gees_work<T: Vend>(n: usize) -> Result<GeesWork<T>, String> {
        Ok(GeesWork {
            work: vec![T::zero(); T::gees_lwork(n)?.max(1)],
            rwork: vec![0.0; n.max(1)],
            bwork: vec![0; n.max(1)],
            ev: vec![T::zero(); 2 * n.max(1)],
        })
    }

    fn gees<T: Vend>(n: usize, a: &mut [T], vs: &mut [T], w: &mut GeesWork<T>) -> Result<(), String> {
        let info = T::gees(n, a, vs, &mut w.ev, &mut w.work, &mut w.rwork, &mut w.bwork);
        if info != 0 {
            return Err(format!("?gees returned {info}"));
        }
        Ok(())
    }

    /// `scipy.linalg.solve_sylvester`: Schur of `A` and of `B^H`, two products in, `?trsyl`, two
    /// products out.
    fn driver_op<T: Vend>(m: usize, n: usize) -> Result<Op, String> {
        struct S<T> {
            inp: DriverInputs<T>,
            aw: Vec<T>,
            bh: Vec<T>,
            u: Vec<T>,
            v: Vec<T>,
            tmp: Vec<T>,
            f: Vec<T>,
            x: Vec<T>,
            wa: GeesWork<T>,
            wb: GeesWork<T>,
            m: usize,
            n: usize,
            out: Outcome,
        }
        let state = S {
            inp: driver_inputs::<T>(m, n),
            aw: vec![T::zero(); m * m],
            bh: vec![T::zero(); n * n],
            u: vec![T::zero(); m * m],
            v: vec![T::zero(); n * n],
            tmp: vec![T::zero(); m * n],
            f: vec![T::zero(); m * n],
            x: vec![T::zero(); m * n],
            wa: gees_work::<T>(m)?,
            wb: gees_work::<T>(n)?,
            m,
            n,
            out: Outcome::Unset,
        };
        Ok(op_from(
            state,
            String::new(),
            |s| {
                s.out = Outcome::Unset;
                Ok(())
            },
            |s, _tk| {
                let (m, n) = (s.m, s.n);
                s.aw.copy_from_slice(&s.inp.a);
                for i in 0..n {
                    for j in 0..n {
                        s.bh[j + i * n] = s.inp.b[i + j * n].conj();
                    }
                }
                gees::<T>(m, &mut s.aw, &mut s.u, &mut s.wa)?;
                gees::<T>(n, &mut s.bh, &mut s.v, &mut s.wb)?;
                // F = U^H C V
                T::gemm(CONJ_TRANS, NO_TRANS, m, n, m, &s.u, m, &s.inp.c, m, &mut s.tmp, m);
                T::gemm(NO_TRANS, NO_TRANS, m, n, n, &s.tmp, m, &s.v, n, &mut s.f, m);
                let mut scale = 0.0f64;
                let info = T::trsyl(TRANS_N, T::TRAN, m, n, &s.aw, &s.bh, &mut s.f, &mut scale);
                if info != 0 {
                    return Err(format!("?trsyl returned {info}"));
                }
                if scale != 1.0 {
                    return Err(format!("?trsyl rescaled the solution (scale = {scale:e})"));
                }
                // X = U Y V^H
                T::gemm(NO_TRANS, NO_TRANS, m, n, m, &s.u, m, &s.f, m, &mut s.tmp, m);
                T::gemm(NO_TRANS, CONJ_TRANS, m, n, n, &s.tmp, m, &s.v, n, &mut s.x, m);
                s.out = Outcome::Solved;
                Ok(())
            },
            |s| check_driver::<T>(s.m, s.n, &s.inp, &s.x, s.out),
        ))
    }

    /// `scipy.linalg.solve_continuous_lyapunov`: one Schur decomposition, `F = U^H Q U`, `?trsyl`
    /// against `R^H`, `X = U Y U^H`.
    fn lyapunov_op<T: Vend>(n: usize) -> Result<Op, String> {
        struct S<T> {
            a: Vec<T>,
            q: Vec<T>,
            aw: Vec<T>,
            u: Vec<T>,
            tmp: Vec<T>,
            f: Vec<T>,
            x: Vec<T>,
            w: GeesWork<T>,
            n: usize,
            out: Outcome,
        }
        let (a, q) = lyapunov_inputs::<T>(n);
        let state = S {
            a,
            q,
            aw: vec![T::zero(); n * n],
            u: vec![T::zero(); n * n],
            tmp: vec![T::zero(); n * n],
            f: vec![T::zero(); n * n],
            x: vec![T::zero(); n * n],
            w: gees_work::<T>(n)?,
            n,
            out: Outcome::Unset,
        };
        Ok(op_from(
            state,
            String::new(),
            |s| {
                s.out = Outcome::Unset;
                Ok(())
            },
            |s, _tk| {
                let n = s.n;
                s.aw.copy_from_slice(&s.a);
                gees::<T>(n, &mut s.aw, &mut s.u, &mut s.w)?;
                T::gemm(CONJ_TRANS, NO_TRANS, n, n, n, &s.u, n, &s.q, n, &mut s.tmp, n);
                T::gemm(NO_TRANS, NO_TRANS, n, n, n, &s.tmp, n, &s.u, n, &mut s.f, n);
                let mut scale = 0.0f64;
                let info = T::trsyl(TRANS_N, T::TRAN, n, n, &s.aw, &s.aw, &mut s.f, &mut scale);
                if info != 0 {
                    return Err(format!("?trsyl returned {info}"));
                }
                if scale != 1.0 {
                    return Err(format!("?trsyl rescaled the solution (scale = {scale:e})"));
                }
                T::gemm(NO_TRANS, NO_TRANS, n, n, n, &s.u, n, &s.f, n, &mut s.tmp, n);
                T::gemm(NO_TRANS, CONJ_TRANS, n, n, n, &s.tmp, n, &s.u, n, &mut s.x, n);
                s.out = Outcome::Solved;
                Ok(())
            },
            |s| check_lyapunov::<T>(s.n, &s.a, &s.q, &s.x, s.out),
        ))
    }
}

#[cfg(any(feature = "link-mkl", feature = "link-openblas", feature = "link-aocl"))]
pub use imp::ops;

/// Whether this binary binds the vendor `?trsyl3` (`vendor-trsyl3`).
pub const HAS_TRSYL3: bool = cfg!(feature = "vendor-trsyl3");

#[cfg(not(any(feature = "link-mkl", feature = "link-openblas", feature = "link-aocl")))]
pub fn ops(
    _dtype: crate::shared::Dtype,
    _family: &str,
    _case: crate::shared::Case,
) -> Result<Vec<crate::op::Op>, String> {
    Err("no vendor library was linked into this binary".to_owned())
}
