# PPP and PPP over Ethernet

The installed `ppp` package supplies all ten commands below. Check `pacman -Ql ppp` for the exact plugin directory and service template. A PPP interface, its underlying Ethernet/VLAN device, its peer profile, and its service instance can all have different names.

| Command | Use it for |
|---|---|
| [`pppd`](pppd.md) | Identify the daemon, owner, options and negotiated interface |
| [`pppoe-discovery`](pppoe-discovery.md) | Distinguish Ethernet discovery from a negotiated session |
| [`pon`](pon.md) | Resolve a named peer before starting it |
| [`poff`](poff.md) | Identify the exact peer before disconnecting it |
| [`plog`](plog.md) | Determine which traditional log the wrapper reads |
| [`chat`](chat.md) | Recognize a PPP connection-script helper |
| [`pppstats`](pppstats.md) | Read bounded, per-interface traffic counters |
| [`lcp_rtt_dump`](lcp_rtt_dump.md) | Decode existing link-control echo measurements |
| [`lcp_rtt_exporter`](lcp_rtt_exporter.md) | Interpret one local metrics snapshot |
| [`pppdump`](pppdump.md) | Recognize the offline PPP record format |

Start with `ip -br link` and `systemctl list-units --all 'ppp@*.service'`. A missing service is inconclusive: NetworkManager or a standalone process can launch `pppd`. Match PID, interface and profile before considering a lifecycle action. Do not collect secrets files, whole peer profiles, raw packet records, complete process arguments or debug transcripts to establish ownership.
