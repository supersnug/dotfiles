# lnstat — sample kernel network tables

```sh
lnstat -d
lnstat -c 3 -i 1 -f rt_cache -k rt_cache:in_no_route
```

`-d` lists files and keys actually exported under `/proc/net/stat`; choose a listed `file:key`. `-f` narrows the table, `-k` the column, `-i` the interval in seconds and `-c` the sample count. `lnstat` combines per-CPU rows. After the initial sample, event columns describe activity over the sampling interval; an `entries` column represents current occupancy.

For repeated neighbor resolution failures, look for `arp_cache` (IPv4) or `ndisc_cache` (IPv6) in `-d` before selecting any key. If the kernel doesn't expose those tables, inspect individual entries with [ip neigh](ip.md). [rtstat](rtstat.md) and [ctstat](ctstat.md) select particular tables by invocation name. `man lnstat` documents field meanings.
