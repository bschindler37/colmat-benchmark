#!/usr/bin/env bash
# Install the AOCL pieces the AOCL arm links (BLIS, libflame, aocl-utils; LP64) from AMD's GCC tarball
# into the per-user prefix `$HOME/opt/AMD/aocl`, where scripts/resolve_aocl_root.sh finds them without
# root (colmat-benchmark#207: the site module `aocl/4.0-aocc` on ohtaka has no libaoclutils).
#
#   scripts/install_aocl.sh [VERSION] [TARBALL]     VERSION: 5.2.0 (default) or 6.0.0
#
# With no TARBALL it downloads `aocl-linux-gcc-<VERSION>.tar.gz` (178 MB / 440 MB), so run it where
# there is network (a compute node has no DNS: download on the login node, or pass a staged TARBALL).
# The tarball is checked against the sha256 below before anything is unpacked. Installed size: ~300 MB
# for 5.2.0. The install is skipped when the resolver already accepts a tree for that version.
set -euo pipefail

version="${1:-5.2.0}"
case "$version" in
    5.2.0) sha=fbad9a554f86130f6442205f9a8e4f3931b254fb2a27575275d3b00979c3804c; series=aocl-5-2 ;;
    6.0.0) sha=208540325a62043057decb8047bacd85015ad3c4e9f829e9de410148711936de; series=aocl-6-0 ;;
    *) echo "unsupported AOCL version '$version' (5.2.0 or 6.0.0)" >&2; exit 2 ;;
esac
name="aocl-linux-gcc-$version"
prefix="${AOCL_INSTALL_PREFIX:-$HOME/opt/AMD/aocl}"
here="$(cd "$(dirname "$0")" && pwd)"

if [[ -e "$prefix/$version/gcc" ]] && AOCL_ROOT="$prefix/$version/gcc" "$here/resolve_aocl_root.sh" >/dev/null 2>&1; then
    echo "AOCL $version already installed under $prefix/$version/gcc"; exit 0
fi

work="$(mktemp -d)"; trap 'rm -rf "$work"' EXIT
tarball="${2:-}"
if [[ -z "$tarball" ]]; then
    tarball="$work/$name.tar.gz"
    curl -fsSL -o "$tarball" "https://download.amd.com/developer/eula/aocl/$series/$name.tar.gz"
fi
echo "$sha  $tarball" | sha256sum -c - >&2 || { echo "sha256 of $tarball is not the one recorded for AOCL $version" >&2; exit 1; }
tar -xzf "$tarball" -C "$work"
(cd "$work/$name" && ./install.sh -t "$prefix" -l blis libflame utils -i lp64 >"$work/install.log" 2>&1) \
    || { cat "$work/install.log" >&2; exit 1; }

# The install is only useful if the resolver (the one the build uses) accepts it.
AOCL_ROOT="$prefix/$version/gcc" "$here/resolve_aocl_root.sh" >/dev/null 2>&1 \
    || AOCL_ROOT="$prefix/$version/gcc/MT" "$here/resolve_aocl_root.sh"
echo "installed AOCL $version under $prefix/$version/gcc"
