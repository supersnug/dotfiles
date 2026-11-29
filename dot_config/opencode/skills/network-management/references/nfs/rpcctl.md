# rpcctl — map local RPC clients to transports

On a Linux NFS client, SunRPC sysfs exposes client objects, transport groups (“switches”) and individual transports (`xprt`). Query the relationship when diagnosing unexpected connection counts:

```sh
rpcctl client show
rpcctl switch show
rpcctl xprt show
```

Follow the identifiers from client to group to destination; compare with the affected mount's server and `nconnect` setting. If the SunRPC sysfs directory is absent, check the kernel and actual mount namespace rather than assuming the server is offline. `set` and `remove` can redirect or disrupt live traffic. See `rpcctl(8)`.
