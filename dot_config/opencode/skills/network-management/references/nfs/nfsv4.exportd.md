# nfsv4.exportd — supply export permissions on a v4-only server

This daemon answers the kernel's export authorization cache requests using `/var/lib/nfs/etab`, maintained by `exportfs`. The packaged `nfsv4-server.service` requires `nfsv4-exportd.service`. It does not require a legacy MOUNT endpoint for v4 clients.

```sh
systemctl cat nfsv4-server.service
systemctl show nfsv4-exportd.service -p ActiveState -p Result
/usr/bin/pkexec --disable-internal-agent /usr/bin/exportfs -s
```

If the daemon is healthy but the client sees access denied, verify its v4 namespace path and permitted `sec=` flavor before changing host rules. On installations using the general server unit, check [rpc.mountd](rpc.mountd.md) instead of launching a second export daemon. See `nfsv4.exportd(8)`.
