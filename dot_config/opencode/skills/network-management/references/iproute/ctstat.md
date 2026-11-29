# ctstat — compatibility view of conntrack statistics

`ctstat` links to `lnstat` but the executable selects the historical `ip_conntrack` table when invoked by this name.

```sh
ctstat -c 2 -i 1
lnstat -d
```

When supported this yields aggregate connection-tracking statistics, not a list of flows or socket owners. Modern kernels may not provide that procfs table; no columns therefore does not mean that there are no connections or that tracking is disabled. Use [ss](ss.md) for host sockets or [lnstat](lnstat.md) for the names actually exported. `man ctstat` resolves to `lnstat(8)`.
