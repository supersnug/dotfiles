# rpc.idmapd — resolve NFSv4 names for the server

This daemon handles kernel upcalls for owner/group translation. Current Linux clients normally use the [nfsidmap](nfsidmap.md) request-key helper; `rpc.idmapd` is principally the server path and a client fallback.

```sh
systemctl cat nfs-idmapd.service
systemctl show nfs-idmapd.service -p ActiveState -p Result
nfsidmap -d
```

For a named owner that resolves on the client only, compare the reported domain and the result of `getent passwd` for that owner on the server. Read `/etc/idmapd.conf` for translation method and domain. Starting an extra foreground daemon can compete for upcalls. See `rpc.idmapd(8)`.
