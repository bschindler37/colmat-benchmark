# `make check-cpu-sets`: the ohtaka-cpu rows against the L3 topology (colmat-benchmark#143), on the
# checked-in synthetic sysfs, and the NUMA-symmetric ohtaka-fat rows (#170), so it runs anywhere.
# On a compute node drop --sysfs-root (or pass --sysfs-root / for ohtaka-fat).
.PHONY: check-cpu-sets
check-cpu-sets:
	python3 scripts/cpu_sets.py check ohtaka-cpu --sysfs-root tests/fixtures/sysfs-ohtaka-cpu
	python3 scripts/cpu_sets.py check ohtaka-fat
	python3 scripts/test_cpu_sets.py -v
