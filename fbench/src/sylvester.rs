//! The Sylvester suite (`colmat-sylvester`): the families, their provider-independent inputs and
//! residual checks, and the colmat row. The vendor row is `sylvester_vendor.rs`.
//!
//! Four families, none of which exists in upstream `faer` (that row is a `skipped` cell, never a
//! missing one):
//!
//! * `trsyl` -- the kernel `op(A) X + X op(B) = scale C` for quasi-triangular `A` (`m x m`) and
//!   `B` (`n x n`), `m x n` shapes. colmat rows are labelled by algorithm: `unblocked` (`?trsyl`),
//!   `blocked` (`?trsyl3`) and `auto` (the library default, which follows `blocked_threshold`).
//!   The vendor rows carry the two notes they can pair with, `unblocked` and `blocked`; `auto` has
//!   no vendor partner by construction.
//! * `trsyl_block` -- colmat's `?trsyl3` tile size (`block=8` ... `block=128`, and `block=default`
//!   for the library's `ILAENV` value). A caller cannot set the vendor's tile size, so it has no
//!   vendor row.
//! * `sylvester` -- the driver `A X + X B = C` from dense `A`, `B`, `C`; the vendor row is the
//!   SciPy recipe (`solve_sylvester`), see `sylvester_vendor.rs`.
//! * `continuous_lyapunov` -- `A X + X A^H = Q`, one Schur decomposition; the vendor row is SciPy's
//!   `solve_continuous_lyapunov`.
//!
//! # Inputs
//!
//! Every input is built here, from seeds that name the case alone, in column-major order, so the
//! colmat row and the vendor row of one cell receive identical bytes and neither is derived from the
//! other's Schur decomposition. The suite is column-major only because the vendor drivers are
//! (`lapack.rs`: LAPACKE's row-major path allocates a transposed copy inside the call).
//!
//! The spectra are kept apart on purpose: the kernel's `A` and `B` have `Re lambda` in `[1, 2]`, so
//! `lambda_i(A) + lambda_j(B)` has real part of at least 2 and the timed path never enters the
//! "nearly common eigenvalues" perturbation (LAPACK `info = 1`); the drivers use
//! `G / sqrt(n) + 2 I` with a seeded dense `G`, whose eigenvalues stay in the right half plane
//! (Lyapunov: `G / sqrt(n) - 2 I`, the left half plane). A cell that nevertheless reports
//! `scale != 1` or a perturbation is a failed check, not a number.

use crate::op::Op;
use crate::shared::*;
use num_complex::Complex64;

pub const KERNEL: &str = "trsyl";
pub const KERNEL_BLOCK: &str = "trsyl_block";
pub const DRIVER: &str = "sylvester";
pub const LYAPUNOV: &str = "continuous_lyapunov";
pub const FAMILIES: &[&str] = &[KERNEL, KERNEL_BLOCK, DRIVER, LYAPUNOV];

/// The `?trsyl3` tile sizes the `trsyl_block` family sweeps (`0` is the library's own choice).
pub const BLOCK_SIZES: &[usize] = &[8, 16, 32, 64, 128, 0];

pub fn is_family(family: &str) -> bool {
    FAMILIES.contains(&family)
}

/// The note of a `trsyl_block` row.
pub fn block_note(block: usize) -> String {
    if block == 0 {
        "block=default".to_owned()
    } else {
        format!("block={block}")
    }
}

/// The scope every row of the suite shares: column-major, one problem, `f64` or `c64`. Anything else
/// is a skip with the reason in it.
pub fn precheck(dtype: Dtype, family: &str, case: Case, order: Order) -> Result<(), String> {
    if order != Order::F {
        return Err(format!(
            "{family} is measured in f order only: the vendor drivers are column-major (LAPACKE's \
             row-major path allocates a transposed copy inside the call), so a c-order cell has no \
             row to pair with"
        ));
    }
    if case.batch != 1 {
        return Err(format!("{family} is measured as one problem (batch 1), not {}", case.batch));
    }
    if !matches!(dtype, Dtype::F64 | Dtype::C64) {
        return Err(format!(
            "{family} is carried in f64 and c64 only: the vendor LAPACK drivers are bound for those two"
        ));
    }
    if family == LYAPUNOV && case.m != case.n {
        return Err(format!(
            "{family} needs a square matrix; {} is not",
            case.shape()
        ));
    }
    Ok(())
}

/// The ops of one cell, dispatched on the row.
pub fn ops(
    row: &str,
    dtype: Dtype,
    family: &str,
    case: Case,
    order: Order,
) -> Result<Vec<Op>, String> {
    if row == crate::ROW_FAER {
        return Err(format!(
            "{family}: upstream faer has no Sylvester solver, so there is no upstream row"
        ));
    }
    precheck(dtype, family, case, order)?;
    if row == crate::ROW_COLMAT {
        fork_ops(dtype, family, case)
    } else {
        crate::sylvester_vendor::ops(dtype, family, case)
    }
}

// ------------------------------------------------------------------------------------- inputs

/// `n x n`, column-major: real `T` gives an upper quasi-triangular matrix (standardized `2 x 2`
/// blocks `[[a, b], [-b, a]]`, eigenvalues `a +- i b`), complex `T` an upper triangular one. The
/// real parts of the eigenvalues are in `[lo, hi]`; the strictly upper part is scaled by
/// `0.5 / sqrt(n)` so the matrix is not pathologically non-normal at any size.
pub fn schur_form<T: Scalar>(n: usize, lo: f64, hi: f64, seed: u64) -> Vec<T> {
    let r = fill_seeded::<f64>(n * n + 3 * n + 3, seed);
    let unit = |k: usize| (r[k] + 1.0) / 2.0;
    let up = 0.5 / (n.max(1) as f64).sqrt();
    let mut out = vec![T::zero(); n * n];
    if T::IS_COMPLEX {
        let im = fill_seeded::<f64>(n * n + n, seed ^ 0xA5A5);
        for j in 0..n {
            for i in 0..j {
                out[i + j * n] = T::from_parts(r[i + j * n] * up, im[i + j * n] * up);
            }
            out[j + j * n] = T::from_parts(lo + (hi - lo) * unit(n * n + j), im[n * n + j]);
        }
    } else {
        for j in 0..n {
            for i in 0..j {
                out[i + j * n] = T::from_f64(r[i + j * n] * up);
            }
        }
        let mut i = 0;
        while i < n {
            let re = lo + (hi - lo) * unit(n * n + i);
            if i + 1 < n && unit(n * n + n + i) < 0.8 {
                let w = 0.2 + 0.8 * unit(n * n + 2 * n + i);
                out[i + i * n] = T::from_f64(re);
                out[(i + 1) + (i + 1) * n] = T::from_f64(re);
                out[i + (i + 1) * n] = T::from_f64(w);
                out[(i + 1) + i * n] = T::from_f64(-w);
                i += 2;
            } else {
                out[i + i * n] = T::from_f64(re);
                i += 1;
            }
        }
    }
    out
}

/// `G / sqrt(n) + shift I` for a seeded dense `G` with entries in `[-1, 1]` (complex: both parts).
pub fn dense_shifted<T: Scalar>(n: usize, shift: f64, seed: u64) -> Vec<T> {
    let mut g = fill_seeded::<T>(n * n, seed);
    let scale = T::from_f64(1.0 / (n.max(1) as f64).sqrt());
    for x in g.iter_mut() {
        *x = x.mul(scale);
    }
    for j in 0..n {
        acc(&mut g[j + j * n], T::from_f64(shift));
    }
    g
}

pub struct KernelInputs<T> {
    pub a: Vec<T>,
    pub b: Vec<T>,
    pub c: Vec<T>,
}

pub fn kernel_inputs<T: Scalar>(m: usize, n: usize) -> KernelInputs<T> {
    KernelInputs {
        a: schur_form::<T>(m, 1.0, 2.0, seed(m, m, 41)),
        b: schur_form::<T>(n, 1.0, 2.0, seed(n, n, 43)),
        c: fill_seeded::<T>(m * n, seed(m, n, 47)),
    }
}

pub struct DriverInputs<T> {
    pub a: Vec<T>,
    pub b: Vec<T>,
    pub c: Vec<T>,
}

pub fn driver_inputs<T: Scalar>(m: usize, n: usize) -> DriverInputs<T> {
    DriverInputs {
        a: dense_shifted::<T>(m, 2.0, seed(m, m, 51)),
        b: dense_shifted::<T>(n, 2.0, seed(n, n, 53)),
        c: fill_seeded::<T>(m * n, seed(m, n, 57)),
    }
}

pub fn lyapunov_inputs<T: Scalar>(n: usize) -> (Vec<T>, Vec<T>) {
    (
        dense_shifted::<T>(n, -2.0, seed(n, n, 61)),
        hermitian::<T>(n, Order::F, seed(n, n, 67)),
    )
}

// ------------------------------------------------------------------------------------ checks

/// `max|residual| <= tol * scale`, the harness's one acceptance form.
pub fn within<T: Scalar>(residual: f64, scale: f64, size: usize, what: &str) -> Result<(), String> {
    let tol = tol_of::<T>(size) * scale.max(1.0);
    if residual.is_finite() && residual <= tol {
        Ok(())
    } else {
        Err(format!("{what} residual {residual:e} exceeds {tol:e}"))
    }
}

/// The outcome a timed call leaves for `check`. `Unset` is the state after `prepare`, so a result
/// that was never computed (the `without_run` test) cannot pass.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Outcome {
    Unset,
    /// the kernel's `scale` and whether LAPACK reported perturbed pivots (`info = 1`)
    Kernel { scale: f64, near_common: bool },
    /// a driver finished without error
    Solved,
    /// a driver reported an error (the text names it)
    Failed(&'static str),
}

/// `A X + X B = scale C` for the kernel, with the stored quasi-triangular `A`, `B`.
pub fn check_kernel<T: Scalar>(
    m: usize,
    n: usize,
    inp: &KernelInputs<T>,
    x: &[T],
    outcome: Outcome,
) -> Result<(), String> {
    match outcome {
        Outcome::Kernel { scale, near_common } => {
            if near_common {
                return Err("the kernel reported nearly common eigenvalues (info = 1): the \
                            inputs are meant to keep the spectra apart"
                    .to_owned());
            }
            if scale != 1.0 {
                return Err(format!("the kernel rescaled the solution (scale = {scale:e})"));
            }
        }
        other => return Err(format!("no kernel result to check ({other:?})")),
    }
    let mut ax = vec![T::zero(); m * n];
    let mut xb = vec![T::zero(); m * n];
    mul(m, m, n, Order::F, &inp.a, x, &mut ax);
    mul(m, n, n, Order::F, x, &inp.b, &mut xb);
    let lhs: Vec<T> = ax.iter().zip(&xb).map(|(p, q)| p.add(*q)).collect();
    let scale = (frob(&inp.a) + frob(&inp.b)) * frob(x);
    within::<T>(max_diff(&lhs, &inp.c), scale, m.max(n), "trsyl")
}

/// `A X + X B = C` for a driver with dense `A`, `B`.
pub fn check_driver<T: Scalar>(
    m: usize,
    n: usize,
    inp: &DriverInputs<T>,
    x: &[T],
    outcome: Outcome,
) -> Result<(), String> {
    match outcome {
        Outcome::Solved => {}
        other => return Err(format!("no driver result to check ({other:?})")),
    }
    let mut ax = vec![T::zero(); m * n];
    let mut xb = vec![T::zero(); m * n];
    mul(m, m, n, Order::F, &inp.a, x, &mut ax);
    mul(m, n, n, Order::F, x, &inp.b, &mut xb);
    let lhs: Vec<T> = ax.iter().zip(&xb).map(|(p, q)| p.add(*q)).collect();
    let scale = (frob(&inp.a) + frob(&inp.b)) * frob(x);
    within::<T>(max_diff(&lhs, &inp.c), scale, m.max(n), "sylvester")
}

/// `A X + X A^H = Q`.
pub fn check_lyapunov<T: Scalar>(
    n: usize,
    a: &[T],
    q: &[T],
    x: &[T],
    outcome: Outcome,
) -> Result<(), String> {
    match outcome {
        Outcome::Solved => {}
        other => return Err(format!("no driver result to check ({other:?})")),
    }
    let mut ax = vec![T::zero(); n * n];
    let mut xah = vec![T::zero(); n * n];
    mul(n, n, n, Order::F, a, x, &mut ax);
    mul_adj_b(n, n, n, Order::F, x, a, &mut xah);
    let lhs: Vec<T> = ax.iter().zip(&xah).map(|(p, r)| p.add(*r)).collect();
    let scale = 2.0 * frob(a) * frob(x);
    within::<T>(max_diff(&lhs, q), scale, n, "continuous_lyapunov")
}

// ---------------------------------------------------------------------------------- colmat row

#[cfg(not(feature = "fork-sylvester"))]
fn fork_ops(_dtype: Dtype, family: &str, _case: Case) -> Result<Vec<Op>, String> {
    Err(format!(
        "{family}: the colmat checkout this harness was built against has no Sylvester API \
         (build_for_faer_rev.sh enables `fork-sylvester` from the checkout itself)"
    ))
}

#[cfg(feature = "fork-sylvester")]
fn fork_ops(dtype: Dtype, family: &str, case: Case) -> Result<Vec<Op>, String> {
    match dtype {
        Dtype::F64 => fork::ops::<f64>(family, case),
        Dtype::C64 => fork::ops::<Complex64>(family, case),
        _ => Err("f64 and c64 only".to_owned()),
    }
}

#[cfg(feature = "fork-sylvester")]
mod fork {
    use super::*;
    use crate::backend::fork_par as parmod;
    use crate::backend::ParCfg;
    use crate::op::{op_from, Token};
    use colmat::dyn_stack::{MemBuffer, MemStack};
    use colmat::linalg::evd::{
        continuous_lyapunov, continuous_lyapunov_scratch, sylvester, sylvester_from_schur_cplx,
        sylvester_from_schur_real, sylvester_from_schur_scratch, sylvester_scratch, SylvesterError,
        SylvesterOp, SylvesterParams, SylvesterSign, TrsylMethod, TrsylParams,
    };
    use colmat::traits::{ComplexField, RealField};
    use colmat::{MatMut, MatRef, Par, Spec};

    fn cfg_par() -> ParCfg {
        match parmod::degree() {
            0 | 1 => ParCfg::Seq,
            n => ParCfg::Rayon(n),
        }
    }

    fn mref<T: ComplexField>(d: &[T], m: usize, n: usize) -> MatRef<'_, T> {
        // SAFETY: `d` holds `m * n` column-major elements and the view borrows it.
        unsafe { MatRef::from_raw_parts(d.as_ptr(), m, n, 1, m as isize) }
    }

    fn mmut<T: ComplexField>(d: &mut [T], m: usize, n: usize) -> MatMut<'_, T> {
        // SAFETY: as `mref`, with an exclusive borrow.
        unsafe { MatMut::from_raw_parts_mut(d.as_mut_ptr(), m, n, 1, m as isize) }
    }

    /// The real kernel for `f64`, the complex one for `c64`: the two entry points differ in name
    /// and bound only.
    pub trait Kernel: Scalar + ComplexField {
        fn solve(
            a: MatRef<'_, Self>,
            b: MatRef<'_, Self>,
            c: MatMut<'_, Self>,
            par: Par,
            stack: &mut MemStack,
            params: Spec<TrsylParams, Self>,
        ) -> (f64, bool);
    }

    impl Kernel for f64 {
        fn solve(
            a: MatRef<'_, f64>,
            b: MatRef<'_, f64>,
            c: MatMut<'_, f64>,
            par: Par,
            stack: &mut MemStack,
            params: Spec<TrsylParams, f64>,
        ) -> (f64, bool) {
            let r = sylvester_from_schur_real::<f64>(
                SylvesterOp::Identity,
                SylvesterOp::Identity,
                SylvesterSign::Plus,
                a,
                b,
                c,
                par,
                stack,
                params,
            );
            (r.scale, r.near_common)
        }
    }

    impl Kernel for Complex64 {
        fn solve(
            a: MatRef<'_, Complex64>,
            b: MatRef<'_, Complex64>,
            c: MatMut<'_, Complex64>,
            par: Par,
            stack: &mut MemStack,
            params: Spec<TrsylParams, Complex64>,
        ) -> (f64, bool) {
            let r = sylvester_from_schur_cplx::<Complex64>(
                SylvesterOp::Identity,
                SylvesterOp::Identity,
                SylvesterSign::Plus,
                a,
                b,
                c,
                par,
                stack,
                params,
            );
            (r.scale, r.near_common)
        }
    }

    pub fn ops<T: Kernel>(family: &str, case: Case) -> Result<Vec<Op>, String>
    where
        T::Real: RealField,
    {
        let (m, n) = (case.m, case.n);
        match family {
            KERNEL => Ok(vec![
                kernel_op::<T>(m, n, "unblocked", TrsylMethod::Unblocked, 0)?,
                kernel_op::<T>(m, n, "blocked", TrsylMethod::Blocked, 0)?,
                kernel_op::<T>(m, n, "auto", TrsylMethod::Auto, 0)?,
            ]),
            KERNEL_BLOCK => BLOCK_SIZES
                .iter()
                .map(|&b| kernel_op::<T>(m, n, &block_note(b), TrsylMethod::Blocked, b))
                .collect(),
            DRIVER => Ok(vec![driver_op::<T>(m, n)?]),
            LYAPUNOV => Ok(vec![lyapunov_op::<T>(m)?]),
            other => Err(format!("{other} is not a Sylvester family")),
        }
    }

    fn kernel_op<T: Kernel>(
        m: usize,
        n: usize,
        note: &str,
        method: TrsylMethod,
        block: usize,
    ) -> Result<Op, String> {
        struct S<T> {
            inp: KernelInputs<T>,
            c: Vec<T>,
            mem: MemBuffer,
            params: TrsylParams,
            par: ParCfg,
            m: usize,
            n: usize,
            out: Outcome,
        }
        let mut spec = Spec::<TrsylParams, T>::default();
        spec.method = method;
        spec.block_size = block;
        let par = cfg_par();
        let inp = kernel_inputs::<T>(m, n);
        let state = S {
            c: inp.c.clone(),
            inp,
            mem: MemBuffer::new(sylvester_from_schur_scratch::<T>(
                m,
                n,
                parmod::shape(par),
                spec,
            )),
            params: spec.config,
            par,
            m,
            n,
            out: Outcome::Unset,
        };
        Ok(op_from(
            state,
            note.to_owned(),
            |s| {
                s.c.copy_from_slice(&s.inp.c);
                s.out = Outcome::Unset;
                Ok(())
            },
            |s, mut tk: Token<'_>| {
                let (m, n) = (s.m, s.n);
                let (scale, near_common) = T::solve(
                    mref(&s.inp.a, m, m),
                    mref(&s.inp.b, n, n),
                    mmut(&mut s.c, m, n),
                    parmod::mk_from(&mut tk, s.par),
                    MemStack::new(&mut s.mem),
                    Spec::new(s.params),
                );
                s.out = Outcome::Kernel { scale, near_common };
                Ok(())
            },
            |s| check_kernel::<T>(s.m, s.n, &s.inp, &s.c, s.out),
        ))
    }

    fn failed(e: SylvesterError) -> &'static str {
        match e {
            SylvesterError::NearCommonEigenvalues => "NearCommonEigenvalues",
            SylvesterError::NoConvergence => "NoConvergence",
        }
    }

    fn driver_op<T: Kernel>(m: usize, n: usize) -> Result<Op, String> {
        struct S<T> {
            inp: DriverInputs<T>,
            x: Vec<T>,
            mem: MemBuffer,
            par: ParCfg,
            m: usize,
            n: usize,
            out: Outcome,
        }
        let par = cfg_par();
        let state = S {
            inp: driver_inputs::<T>(m, n),
            x: vec![T::zero(); m * n],
            mem: MemBuffer::new(sylvester_scratch::<T>(
                m,
                n,
                parmod::shape(par),
                Spec::<SylvesterParams, T>::default(),
            )),
            par,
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
            |s, mut tk: Token<'_>| {
                let (m, n) = (s.m, s.n);
                let r = sylvester::<T>(
                    mref(&s.inp.a, m, m),
                    mref(&s.inp.b, n, n),
                    mref(&s.inp.c, m, n),
                    mmut(&mut s.x, m, n),
                    parmod::mk_from(&mut tk, s.par),
                    MemStack::new(&mut s.mem),
                    Spec::<SylvesterParams, T>::default(),
                );
                s.out = match r {
                    Ok(()) => Outcome::Solved,
                    Err(e) => Outcome::Failed(failed(e)),
                };
                Ok(())
            },
            |s| check_driver::<T>(s.m, s.n, &s.inp, &s.x, s.out),
        ))
    }

    fn lyapunov_op<T: Kernel>(n: usize) -> Result<Op, String> {
        struct S<T> {
            a: Vec<T>,
            q: Vec<T>,
            x: Vec<T>,
            mem: MemBuffer,
            par: ParCfg,
            n: usize,
            out: Outcome,
        }
        let par = cfg_par();
        let (a, q) = lyapunov_inputs::<T>(n);
        let state = S {
            a,
            q,
            x: vec![T::zero(); n * n],
            mem: MemBuffer::new(continuous_lyapunov_scratch::<T>(
                n,
                parmod::shape(par),
                Spec::<SylvesterParams, T>::default(),
            )),
            par,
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
            |s, mut tk: Token<'_>| {
                let n = s.n;
                let r = continuous_lyapunov::<T>(
                    mref(&s.a, n, n),
                    mref(&s.q, n, n),
                    mmut(&mut s.x, n, n),
                    parmod::mk_from(&mut tk, s.par),
                    MemStack::new(&mut s.mem),
                    Spec::<SylvesterParams, T>::default(),
                );
                s.out = match r {
                    Ok(()) => Outcome::Solved,
                    Err(e) => Outcome::Failed(failed(e)),
                };
                Ok(())
            },
            |s| check_lyapunov::<T>(s.n, &s.a, &s.q, &s.x, s.out),
        ))
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn real_schur_form_is_quasi_triangular_with_standardized_blocks() {
        let n = 37;
        let t = schur_form::<f64>(n, 1.0, 2.0, 5);
        let mut blocks = 0;
        let mut i = 0;
        while i < n {
            // nothing below the first subdiagonal
            for r in i + 2..n {
                assert_eq!(t[r + i * n], 0.0);
            }
            if i + 1 < n && t[(i + 1) + i * n] != 0.0 {
                // standardized: equal diagonal, off-diagonal of opposite sign
                assert_eq!(t[i + i * n], t[(i + 1) + (i + 1) * n]);
                assert!(t[i + (i + 1) * n] * t[(i + 1) + i * n] < 0.0);
                blocks += 1;
                i += 2;
            } else {
                assert!(t[i + i * n] >= 1.0 && t[i + i * n] <= 2.0);
                i += 1;
            }
        }
        assert!(blocks > 0, "an f64 input without 2x2 blocks measures nothing the real kernel does");
    }

    #[test]
    fn complex_schur_form_is_upper_triangular() {
        let n = 9;
        let t = schur_form::<Complex64>(n, 1.0, 2.0, 5);
        for j in 0..n {
            for i in j + 1..n {
                assert_eq!(t[i + j * n], Complex64::new(0.0, 0.0));
            }
            assert!(t[j + j * n].re >= 1.0 && t[j + j * n].re <= 2.0);
        }
    }

    #[test]
    fn scope_is_column_major_single_problem_f64_c64() {
        let case = Case { m: 8, n: 8, k: None, batch: 1 };
        assert!(precheck(Dtype::F64, KERNEL, case, Order::F).is_ok());
        assert!(precheck(Dtype::C64, LYAPUNOV, case, Order::F).is_ok());
        assert!(precheck(Dtype::F64, KERNEL, case, Order::C).is_err());
        assert!(precheck(Dtype::F32, KERNEL, case, Order::F).is_err());
        assert!(precheck(Dtype::F64, KERNEL, Case { batch: 2, ..case }, Order::F).is_err());
        assert!(precheck(Dtype::F64, LYAPUNOV, Case { n: 9, ..case }, Order::F).is_err());
    }

    #[test]
    fn upstream_row_is_a_skip() {
        let case = Case { m: 8, n: 8, k: None, batch: 1 };
        for family in FAMILIES {
            assert!(ops(crate::ROW_FAER, Dtype::F64, family, case, Order::F).is_err());
        }
    }
}
