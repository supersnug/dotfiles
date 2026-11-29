# iptables-legacy-save — snapshot legacy IPv4

For a host retaining legacy rules, run `iptables-legacy-save` rather than `iptables-save`. The legacy dispatcher's `save4` is equivalent. Check stderr and the return status, and inspect the saved table headers, policies, chains and ordered rules. A small or empty dump can mean no available tables in this backend, not that the host permits all traffic.

Save a full baseline before a migration; `-t filter` narrows the snapshot and `-c` includes counters if required. Preserve the source managing boot separately. For rollback use [iptables-legacy-restore](iptables-legacy-restore.md); using unsuffixed restore could populate the other backend while leaving the bad legacy rules active.

Local references: `man iptables-save`, `man xtables-legacy`.
