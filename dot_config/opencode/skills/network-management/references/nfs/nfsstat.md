# nfsstat — separate client and server counters

Use `-m` on a client to see negotiated mount options. On a host serving and consuming NFS, explicitly select which side to measure:

```sh
nfsstat -m
nfsstat -c -4
nfsstat -s -4
```

Repeat the relevant counter view around a known request. Counts are cumulative and cover the entire role on this host; a high lifetime count does not identify a slow mount. Use [mountstats](mountstats.md) for that mount, or [nfsiostat](nfsiostat.md) for a bounded interval. See `nfsstat(8)`.
