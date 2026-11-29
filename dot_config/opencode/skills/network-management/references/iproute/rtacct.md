# rtacct — route-realm accounting

```sh
ip -4 route show table all
rtacct -asz
```

Realms are optional accounting tags on routes or policy rules. `rtacct` reads the kernel's per-realm packet and byte counters. `-a -s` requests absolute counts without advancing the tool's history; `-z` includes zeros. If a known realm number such as `1` is used locally, `rtacct -as 1` limits the display to it.

Without configured realms or kernel route-accounting support, output may be empty or `/proc/net/rt_acct` unavailable. This says little about interface traffic; use [ifstat](ifstat.md) for that question. Realm names can be mapped in iproute2's `rt_realms` file. See `man rtacct` and `man ip-route`.
