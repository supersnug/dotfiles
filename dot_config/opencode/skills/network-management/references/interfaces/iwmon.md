# iwmon — read wireless control events

Use `iwmon --read "$trace"` on an existing local nl80211 netlink PCAP to follow scan, association and disconnect events in time order. `iwmon --analyze "$trace"` provides an offline summary. Match events to the relevant interface and attempt; a completed scan does not prove association or DHCP success.

Unlike `iw dev "$ifname" link`, this tool interprets control traffic over time. Running it without an input file starts live monitoring, so supply `--read` for an offline review. Traces can contain SSIDs and hardware addresses; report the relevant event rather than sharing the raw capture. See `iwmon --help`.
