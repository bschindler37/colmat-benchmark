//! driver-bench, the colmat-rs side: `cholesky_in_place` and the partial-pivoting
//! `lu_in_place` on `Par::Seq`, one JSONL record per sample on stdout (see `../../README.md`).

use colmat::dyn_stack::{MemBuffer, MemStack};
use colmat::linalg::cholesky::llt::factor::{cholesky_in_place, cholesky_in_place_scratch};
use colmat::linalg::lu::partial_pivoting::factor::{lu_in_place, lu_in_place_scratch};
use colmat::{Mat, Par, c64};

include!("../../common.rs");

trait S: colmat::traits::ComplexField + Copy {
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

fn run<T: S>(primitive: &str) {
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
			let req = lu_in_place_scratch::<usize, T>(n, n, Par::Seq.shape(), Default::default());
			let mut mem = MemBuffer::new(req);
			let _ = lu_in_place(
				a.as_mut(),
				&mut perm,
				&mut perm_inv,
				Par::Seq,
				MemStack::new(&mut mem),
				Default::default(),
			);
			let residual = lu_residual(n, &value, &|i, j| a[(i, j)].get(), &perm, T::COMPLEX, eps);
			assert!(
				residual < RESIDUAL_LIMIT,
				"lu {} {n}: residual {residual:e}",
				T::NAME
			);
			let samples = measure(|| {
				a.copy_from(&src);
				let t = Instant::now();
				let _ = lu_in_place(
					a.as_mut(),
					&mut perm,
					&mut perm_inv,
					Par::Seq,
					MemStack::new(&mut mem),
					Default::default(),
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
			let req = cholesky_in_place_scratch::<T>(n, Par::Seq.shape(), Default::default());
			let mut mem = MemBuffer::new(req);
			cholesky_in_place(
				a.as_mut(),
				Default::default(),
				Par::Seq,
				MemStack::new(&mut mem),
				Default::default(),
			)
			.unwrap();
			let residual = llt_residual(n, &value, &|i, j| a[(i, j)].get(), T::COMPLEX, eps);
			assert!(
				residual < RESIDUAL_LIMIT,
				"llt {} {n}: residual {residual:e}",
				T::NAME
			);
			let samples = measure(|| {
				a.copy_from(&src);
				let t = Instant::now();
				cholesky_in_place(
					a.as_mut(),
					Default::default(),
					Par::Seq,
					MemStack::new(&mut mem),
					Default::default(),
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
