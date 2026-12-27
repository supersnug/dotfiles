# Local packet, socket and traffic diagnostics

Start with [the route/neighbor lookup](../iproute/ip.md) or [the local listener](../iproute/ss.md). Both inspect existing state without sending traffic. Use an active test only for the specific local endpoint under diagnosis.

| Need | Utility |
|---|---|
| Compare IPv4 and IPv6 loopback echo; distinguish missing replies from socket errors | [ping](ping.md) |
| Understand an on-link IPv4 ARP test | [arping](arping.md) |
| Interpret hop/MTU reports or ICMP timestamp offsets | [tracepath](tracepath.md), [clockdiff](clockdiff.md) |
| Trace the path to one owned peer once, or compare replies across several cycles | [traceroute](traceroute.md), [mtr](mtr.md) |
| Check one known local TCP endpoint | [nc / nc.openbsd / netcat](nc.md) |
| Check whether packets from a local test were visible; extract selected fields | [tcpdump](tcpdump.md), [tshark](tshark.md) |
| Measure throughput between two controlled endpoints | [iperf3](iperf3.md) |
| Diagnose an existing local stream or the relay's execution environment | [socat / socat1](socat.md), [filan](filan.md), [procan](procan.md) |
| Recognize packaged relay helpers and their different traffic patterns | [socat-broker.sh](socat-broker.md), [socat-chain.sh](socat-chain.md), [socat-mux.sh](socat-mux.md) |
| Identify socket owners or the capabilities they hold | [lsof](lsof.md), [fuser](fuser.md), [netcap](netcap.md) |
| See bind/connect failures in your own command | [strace](strace.md) |
| Watch per-interface traffic rates | [nload](nload.md) |
| Attribute current traffic to a local process or check recorded interface totals | [nethogs](nethogs.md), [vnstat](vnstat.md) |
| Examine a local InfiniBand/RDMA adapter, port, verbs event or performance counter | [ibstat](ibstat.md), [ibstatus](ibstatus.md), [ibv_devices](ibv_devices.md), [ibv_devinfo](ibv_devinfo.md), [ibv_asyncwatch](ibv_asyncwatch.md), [perfquery](perfquery.md) |

For per-layer counters use [ifstat](../iproute/ifstat.md), [nstat](../iproute/nstat.md), [tc](../iproute/tc.md) and [rdma](../iproute/rdma.md). For queries needing privileges follow the [desktop authorization instructions](../../SKILL.md#authentication). Loopback tests exercise the local stack, not the physical link, gateway or Internet.
