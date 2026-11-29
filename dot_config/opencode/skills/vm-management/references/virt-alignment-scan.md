# virt-alignment-scan — check partition boundaries

`virt-alignment-scan --format="$fmt" -a "$image"` reports the offset and alignment for each detected partition. Specify a particular image rather than scanning all domains. Exit 0 means alignment of at least 64 KiB, 1 an error, 2 alignment below 64 KiB and 3 below 4 KiB (`man virt-alignment-scan`).

This is a diagnostic; it does not move partitions. Correlate a poor result with the actual storage workload before planning a copy/repartition.
