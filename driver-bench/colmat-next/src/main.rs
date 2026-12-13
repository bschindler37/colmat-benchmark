//! driver-bench, the colmat-next side: `llt_in_place` and `lu_in_place` of `colmat-lapack` on
//! `NativeBackend` and `Par::Seq`, one JSONL record per sample on stdout (see
//! `../../README.md`).

use colmat_core::{Backend, Mat, NativeBackend, Par, c64};
use colmat_lapack::cholesky::{LltRegularization, llt_in_place, llt_in_place_scratch};
use colmat_lapack::lu::{lu_in_place, lu_in_place_scratch};
use dyn_stack::{MemBuffer, MemStack};

include!("../../common.rs");

trait S: colmat_traits::ComplexField + Copy where
	NativeBackend: Backend<Self>,
{
	const NAME: &'static str;
	const COMPLEX: bool;
	fn mk(v: C) -> Self;
	fn get(self) -> C;
}
impl S for f64 {
	const NAME: &'static str = "f64";
	const COMPLEX: bool = false;
	fn mk(v: C) -> Self {
		v.0
	}
	fn get(self) -> C {
		(self, 0.0)
	}
}
impl S for c64 {
	const NAME: &'static str = "c64";
	const COMPLEX: bool = true;
	fn mk(v: C) -> Self {
		c64::new(v.0, v.1)
	}
	fn get(self) -> C {
		(self.re, self.im)
	}
}

/// `dst ← src`, element by element (outside the timed region).
fn copy<T: Copy>(dst: &mut Mat<T>, src: &Mat<T>) {
	for j in 0..src.ncols() {
		for i in 0..src.nrows() {
			dst[(i, j)] = src[(i, j)];
		}
	}
}

fn run<T: S>(primitive: &str)
where
	NativeBackend: Backend<T>,
{
	let isa = isa();
	let eps = f64::EPSILON;
	for n in sizes() {
		if primitive == "lu" {
			let value = |i, j| {
				let v = lu_value(i, j);
				if T::COMPLEX { v } else { (v.0, 0.0) }
			};
			let src = Mat::<T>::from_fn(n, n, |i, j| T::mk(value(i, j)));
			let mut a = src.clone();
			let mut perm = vec![0usize; n];
			let mut perm_inv = vec![0usize; n];
			let req =
				lu_in_place_scratch::<T, _>(&NativeBackend, n, n, a.col_stride(), Par::Seq.shape())
					.caller_backed(1);
			let mut mem = MemBuffer::new(req);
			let _ = lu_in_place(
				&NativeBackend,
				a.as_mut().as_dyn_stride_mut(),
				&mut perm,
				&mut perm_inv,
				Par::Seq,
				MemStack::new(&mut mem),
			);
			let residual = lu_residual(n, &value, &|i, j| a[(i, j)].get(), &perm, T::COMPLEX, eps);
			assert!(
				residual < RESIDUAL_LIMIT,
				"lu {} {n}: residual {residual:e}",
				T::NAME
			);
			let samples = measure(|| {
				copy(&mut a, &src);
				let t = Instant::now();
				let _ = lu_in_place(
					&NativeBackend,
					a.as_mut().as_dyn_stride_mut(),
					&mut perm,
					&mut perm_inv,
					Par::Seq,
					MemStack::new(&mut mem),
				);
				t.elapsed()
			});
			let cell = Cell {
				primitive,
				dtype: T::NAME,
				n,
				col_stride: a.col_stride(),
				scratch_bytes: req.size_bytes(),
				residual,
			};
			emit(&cell, &samples, &isa);
		} else {
			let value = |i, j| {
				let v = llt_value(i, j, n);
				if T::COMPLEX { v } else { (v.0, 0.0) }
			};
			let src = Mat::<T>::from_fn(n, n, |i, j| T::mk(value(i, j)));
			let mut a = src.clone();
			let req =
				llt_in_place_scratch::<T, _>(&NativeBackend, n, a.col_stride(), Par::Seq.shape())
					.caller_backed(1);
			let mut mem = MemBuffer::new(req);
			llt_in_place(
				&NativeBackend,
				a.as_mut().as_dyn_stride_mut(),
				LltRegularization::default(),
				Par::Seq,
				MemStack::new(&mut mem),
			)
			.unwrap();
			let residual = llt_residual(n, &value, &|i, j| a[(i, j)].get(), T::COMPLEX, eps);
			assert!(
				residual < RESIDUAL_LIMIT,
				"llt {} {n}: residual {residual:e}",
				T::NAME
			);
			let samples = measure(|| {
				copy(&mut a, &src);
				let t = Instant::now();
				llt_in_place(
					&NativeBackend,
					a.as_mut().as_dyn_stride_mut(),
					LltRegularization::default(),
					Par::Seq,
					MemStack::new(&mut mem),
				)
				.unwrap();
				t.elapsed()
			});
			let cell = Cell {
				primitive,
				dtype: T::NAME,
				n,
				col_stride: a.col_stride(),
				scratch_bytes: req.size_bytes(),
				residual,
			};
			emit(&cell, &samples, &isa);
		}
	}
}

fn main() {
	let (primitive, dtype) = args();
	match dtype.as_str() {
		"f64" => run::<f64>(&primitive),
		_ => run::<c64>(&primitive),
	}
}
