//! Per-cell policy a suite declares: a wall-clock cap per cell shape/size, and cells the arm
//! legitimately omits (colmat-benchmark#189, #190).
//!
//! The recorder exports the declaration from `benchmarks/cell_policy.yaml` as two environment
//! variables, because the toolkit's suite schema is closed and the harness takes no config file:
//!
//! * `FBENCH_CELL_CAPS`: `family|shape|threads[|row]=seconds;...`, first match wins, `*` matches anything.
//! * `FBENCH_CELL_OMIT`: `family|shape|threads[|row]=reason;...`, same matching; the reason has no `;`.
//!
//! The optional fourth field is the engine row (`colmat`, `faer`, `lapack-mkl`, ...); a trailing `*`
//! matches a prefix (`lapack-*`), and an absent field matches every row.
//!
//! An explicit `--cell-timeout` always beats a declared cap. A cell with no matching entry keeps the
//! flat default.

struct Entry {
    family: String,
    shape: String,
    threads: String,
    row: String,
    value: String,
}

pub struct CellPolicy {
    caps: Vec<Entry>,
    omit: Vec<Entry>,
}

fn parse(text: &str) -> Result<Vec<Entry>, String> {
    let mut out = Vec::new();
    for item in text.split(';').map(str::trim).filter(|i| !i.is_empty()) {
        let (key, value) = item
            .split_once('=')
            .ok_or_else(|| format!("cell policy entry {item:?} is not `family|shape|threads=value`"))?;
        let parts: Vec<&str> = key.split('|').collect();
        if !(3..=4).contains(&parts.len()) || parts.iter().any(|p| p.is_empty()) || value.trim().is_empty() {
            return Err(format!("cell policy entry {item:?} is not `family|shape|threads=value`"));
        }
        out.push(Entry {
            family: parts[0].to_owned(),
            shape: parts[1].to_owned(),
            threads: parts[2].to_owned(),
            row: parts.get(3).map_or("*", |r| *r).to_owned(),
            value: value.trim().to_owned(),
        });
    }
    Ok(out)
}

fn find<'a>(
    entries: &'a [Entry],
    row: &str,
    family: &str,
    shape: &str,
    threads: usize,
) -> Option<&'a Entry> {
    let t = threads.to_string();
    let hit = |pattern: &str, actual: &str| match pattern.strip_suffix('*') {
        Some(prefix) => actual.starts_with(prefix),
        None => pattern == actual,
    };
    entries.iter().find(|e| {
        hit(&e.row, row) && hit(&e.family, family) && hit(&e.shape, shape) && hit(&e.threads, &t)
    })
}

impl CellPolicy {
    pub fn parse(caps: &str, omit: &str) -> Result<Self, String> {
        let caps = parse(caps)?;
        for e in &caps {
            e.value
                .parse::<u64>()
                .map_err(|_| format!("cell cap {:?} is not a number of seconds", e.value))?;
        }
        Ok(Self { caps, omit: parse(omit)? })
    }

    pub fn from_env() -> Result<Self, String> {
        let get = |k: &str| std::env::var(k).unwrap_or_default();
        Self::parse(&get("FBENCH_CELL_CAPS"), &get("FBENCH_CELL_OMIT"))
    }

    /// The declared cap in seconds for this cell, if an entry matches.
    pub fn cap(&self, row: &str, family: &str, shape: &str, threads: usize) -> Option<u64> {
        find(&self.caps, row, family, shape, threads).and_then(|e| e.value.parse().ok())
    }

    /// The declared reason this cell is omitted by the arm, if an entry matches.
    pub fn omitted(&self, row: &str, family: &str, shape: &str, threads: usize) -> Option<&str> {
        find(&self.omit, row, family, shape, threads).map(|e| e.value.as_str())
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn first_match_wins_and_star_matches_anything() {
        let p = CellPolicy::parse("full_piv_lu|8192|*=7200;*|8192|*=5400", "svd_thin|8192|128=too slow").unwrap();
        assert_eq!(p.cap("colmat", "full_piv_lu", "8192", 16), Some(7200));
        assert_eq!(p.cap("colmat", "lu", "8192", 16), Some(5400));
        assert_eq!(p.cap("colmat", "lu", "4096", 16), None);
        assert_eq!(p.omitted("colmat", "svd_thin", "8192", 128), Some("too slow"));
        assert_eq!(p.omitted("colmat", "svd_thin", "8192", 64), None);
    }

    #[test]
    fn the_row_axis_selects_the_vendor_row_only() {
        let p = CellPolicy::parse("", "full_piv_lu|8192|*|lapack-*=vendor only;lu|8|*|colmat=exact").unwrap();
        assert_eq!(p.omitted("lapack-mkl", "full_piv_lu", "8192", 16), Some("vendor only"));
        assert_eq!(p.omitted("colmat", "full_piv_lu", "8192", 16), None);
        assert_eq!(p.omitted("faer", "full_piv_lu", "8192", 16), None);
        assert_eq!(p.omitted("colmat", "lu", "8", 1), Some("exact"));
        assert_eq!(p.omitted("faer", "lu", "8", 1), None);
    }

    #[test]
    fn a_cap_row_axis_selects_that_row_only() {
        let p = CellPolicy::parse("gemm|8x8x8|*|colmat=1;gemm|8x8x8|*|lapack-*=7", "").unwrap();
        assert_eq!(p.cap("colmat", "gemm", "8x8x8", 1), Some(1));
        assert_eq!(p.cap("lapack-mkl", "gemm", "8x8x8", 1), Some(7));
        assert_eq!(p.cap("faer", "gemm", "8x8x8", 1), None);
    }

    #[test]
    fn malformed_entries_are_refused() {
        assert!(CellPolicy::parse("lu|8192=5", "").is_err());
        assert!(CellPolicy::parse("lu|8192|*=abc", "").is_err());
        assert!(CellPolicy::parse("", "lu|8192|*=").is_err());
        assert!(CellPolicy::parse("lu|8192|*|colmat|x=5", "").is_err());
    }
}
