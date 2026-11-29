# ibstat — inspect local InfiniBand channel-adapter ports

```sh
ibstat -l
ibstat -s
ibstat mlx5_0 1
```

Use an adapter name from the first call and its actual port number. Compare `Physical state`, logical `State`, link layer and rate. For an InfiniBand port, physical `LinkUp` without logical `Active` points toward port initialization or subnet-manager state rather than an IP route. A RoCE device can report link layer Ethernet; do not require an InfiniBand LID there. Map the port to its netdev with [rdma link](../iproute/rdma.md). `man ibstat`.
