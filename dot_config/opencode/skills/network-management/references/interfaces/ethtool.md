# ethtool — inspect Ethernet negotiation and driver counters

Select a physical NIC with `ip -brief link` and resolve its driver before interpreting its throughput:

```sh
ethtool -i "$ifname"
ethtool "$ifname"
ip -s link show dev "$ifname"
ethtool -S "$ifname"
```

`Link detected`, negotiated speed/duplex, local advertised modes and partner-advertised modes distinguish no carrier from an unexpectedly slow negotiation. A virtual device may not expose physical modes or standards-based counters. `-S` field names depend on the driver. Compare **deltas** over the same interval, not historical totals. Increasing CRC/frame errors point toward checking cable, port and peer; rising drops need not indicate a bad cable.

`ethtool -k "$ifname"` shows offloads; `[fixed]` means the driver cannot change it. `-g` shows ring limits versus current settings, `-l` channel counts and `-c` interrupt coalescing. Read support before attempting a change. If testing an approved adjustment, record the exact prior value, change one setting, measure the same workload, and restore/verify if there is no improvement. Speed/duplex changes can immediately break the management path; coordinate both ends, and use a persistent NetworkManager setting only if the change should survive reconnection. See `man ethtool`.
