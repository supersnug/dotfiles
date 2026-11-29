# rpc.nfsd — configure the in-kernel NFS server

This userspace entry point configures server threads, sockets and versions, then exits. Absence of a long-running userspace `rpc.nfsd` process is expected. The installed general server unit prefers `nfsdctl autostart` and falls back to `rpc.nfsd`; the v4-specific unit uses `rpc.nfsd -N 3`.

```sh
systemctl cat nfs-server.service nfsv4-server.service
cat /proc/fs/nfsd/threads
cat /proc/fs/nfsd/versions
```

A positive thread count indicates kernel workers. Missing files warrant checking `proc-fs-nfsd.mount` and the selected unit before diagnosing a remote client. A count argument changes running capacity; **zero shuts the server down**. See `rpc.nfsd(8)`.
