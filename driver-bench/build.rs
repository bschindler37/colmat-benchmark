// Shared by the two driver-bench crates (`build = "../build.rs"`): names the candidate, reads
// the measured library's revision from the crate's `Cargo.lock` and the toolchain from `rustc`,
// so that every record carries them.

fn main() {
	let pkg = std::env::var("CARGO_PKG_NAME").unwrap();
	let (candidate, lib) = match pkg.as_str() {
		"driver-bench-colmat-next" => ("colmat-next", "colmat-core"),
		"driver-bench-colmat-rs" => ("colmat-rs", "colmat"),
		other => panic!("unknown driver-bench crate {other}"),
	};
	let dir = std::env::var("CARGO_MANIFEST_DIR").unwrap();
	let lock = std::fs::read_to_string(format!("{dir}/Cargo.lock"))
		.expect("driver-bench builds with its committed Cargo.lock (cargo build --locked)");
	let revision = lock
		.split("[[package]]")
		.find(|p| p.contains(&format!("\nname = \"{lib}\"\n")))
		.and_then(|p| p.lines().find(|l| l.starts_with("source = \"git+")))
		.and_then(|l| l.trim_end_matches('"').rsplit('#').next())
		.expect("the measured library is a git dependency in Cargo.lock")
		.to_string();
	let rustc = std::env::var("RUSTC").unwrap_or_else(|_| "rustc".into());
	let version = std::process::Command::new(rustc)
		.arg("-V")
		.output()
		.unwrap();
	let version = String::from_utf8(version.stdout).unwrap();
	println!("cargo:rustc-env=DRIVER_BENCH_CANDIDATE={candidate}");
	println!("cargo:rustc-env=DRIVER_BENCH_REVISION={revision}");
	println!("cargo:rustc-env=DRIVER_BENCH_RUSTC={}", version.trim());
	println!("cargo:rerun-if-changed=Cargo.lock");
	println!("cargo:rerun-if-changed=../build.rs");
}
