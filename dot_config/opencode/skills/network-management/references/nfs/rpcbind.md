# rpcbind — resolve RPC program numbers into addresses

Services such as NFSv3 mountd register their endpoints with the local binder. Check the socket **and** service on the server: socket activation can leave the service inactive until needed.

```sh
systemctl show rpcbind.socket rpcbind.service -p Id -p ActiveState
systemctl cat rpcbind.socket
```

The socket unit controls listener addresses under socket activation. If registration is expected, verify it with [rpcinfo](rpcinfo.md). Do not start rpcbind solely because a v4-only server lacks a MOUNT mapping; NFSv4 normally uses TCP 2049 directly. See `rpcbind(8)`.
