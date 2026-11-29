# nfsdctl — query the kernel NFS server

Use argument-free query forms on the server to distinguish “no listener”, “wrong version” and “no workers”:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/nfsdctl listener
/usr/bin/pkexec --disable-internal-agent /usr/bin/nfsdctl version
/usr/bin/pkexec --disable-internal-agent /usr/bin/nfsdctl threads
```

Match the address, transport and enabled versions against the client's mount request. A healthy listener says nothing about the export ACL; check [exportfs](exportfs.md) next. Supplying values to these subcommands can change the server. If the kernel lacks the required control interface, consult the unit and procfs checks in [rpc.nfsd](rpc.nfsd.md). See `nfsdctl(8)`.
