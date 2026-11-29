# bpftune — explain changes made by a running tuner

A bare `bpftune` starts an active tuning daemon; it is not an inventory command. Check `systemctl is-active bpftune.service`, `systemctl cat bpftune.service` and, for this boot, `journalctl -b -u bpftune.service --no-pager`. If the daemon is already running, query its local control endpoint:

```sh
bpftune -q help
bpftune -q tuners
bpftune -q summary
bpftune -q jstatus
bpftune -q rollback
```

`tuners` identifies the plugins actually loaded and their state. `summary` attributes changes to the tuners; `jstatus` reports structured current status. `rollback` is a **query about** changes needed to revert, not an instruction to perform them. By contrast the daemon startup option `-R` requests restoration of previous sysctl values on exit. The packaged systemd unit starts `/usr/bin/bpftune` without `-R`; don't assume stopping the service restores settings. `-S` performs an active support probe and is unnecessary for reading an existing daemon. If queries fail, inspect unit configuration and logs for a different port, startup failure or authorization error instead of starting a second instance.

| Packaged plugin (`/usr/lib/bpftune/`) | What to look for in a report |
|---|---|
| `ip_frag_tuner.so` | Reassembly pressure and memory limits; compare IPv4 versus IPv6. |
| `neigh_table_tuner.so` | Neighbor allocation and garbage collection pressure, not firewall ARP rules. |
| `net_buffer_tuner.so` | Receive backlog or NAPI budget changes versus drops and scheduling delay. |
| `netns_tuner.so` | Namespace context for events. Per-namespace decisions require kernel support. |
| `route_table_tuner.so` | Route-table-related tuning; check actual loaded status and reported tunables. |
| `sysctl_tuner.so` | Detects administrator writes conflicting with a tuner's managed sysctls; a disabled tuner can reflect an intentional manual override. |
| `tcp_buffer_tuner.so` | TCP socket memory thresholds and buffer growth under pressure. |
| `tcp_conn_tuner.so` | Per-connection congestion control choices; a socket's algorithm may differ from the global default. |
| `udp_buffer_tuner.so` | UDP memory and receive buffering; check the context before comparing limits. |

To explain a changed setting, match the tuner, tunable, namespace and time with the application's symptom and independent readings. A current value differing from the boot sysctl file does not identify who changed it. Plugin `.so` files are daemon-loaded modules, not commands.

Local sources: `man bpftune` and its packaged `bpftune-*` plugin manuals, `bpftune --help`, `pacman -Ql bpftune-git`, `/usr/lib/systemd/system/bpftune.service`.
