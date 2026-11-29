# perfquery — local InfiniBand port counters

This rdma-core utility queries the InfiniBand performance management agent; it is distinct from Linux `perf`. With a configured local IB management port, `perfquery` without a destination requests **local port** counters; `perfquery -x` requests extended counters if supported. Confirm the selected local adapter/port first with [ibstat](ibstat.md); `-C` and `-P` specify the local adapter and port when needed.

Compare snapshots of the same counter. `PortXmitData` and `PortRcvData` are in units of **four octets**; multiply the difference by four before dividing by elapsed seconds for bytes/s. Packet and error counters have their own units. A missing performance agent or inaccessible management device differs from a zero counter. `-r` resets after reading and `-R` resets without reading; neither belongs in a measurement of existing totals. `man perfquery`.
