# nfsiostat — measure a bounded interval on one mount

During the affected read or write workload on the client:

```sh
nfsiostat 2 4 /mnt/projects
```

The first row set summarizes activity since mounting. The next three cover successive two-second intervals. Compare retransmissions, average queue time, average RTT and average execution time. High queue time before transmission points to client-side waiting; high RTT includes both network transit and server response time. Confirm with server-side measurements before attributing latency to a link or disk. See `nfsiostat(8)`.
