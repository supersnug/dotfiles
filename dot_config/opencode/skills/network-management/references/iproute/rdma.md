# rdma — map an RDMA port to the local network device

```sh
rdma dev show
rdma link show
rdma resource show
rdma statistic show link mlx5_0/1
```

Replace `mlx5_0/1` with an actual device/port from `link show`. Match port state, physical state and associated netdev (when present) to the interface in `ip link`. A device existing without an active port is different from an active port with no workload. `resource show` summarizes local RDMA resources; queue pairs and completion queues are not TCP sockets, so they won't appear as established connections in `ss`.

Statistics depend on the driver and its enabled counters. Compare the same port twice; a host with no registered RDMA device has nothing to measure. `rdma monitor` watches later RDMA events (Ctrl-C to stop). See `man rdma-link`, `man rdma-resource`, `man rdma-statistic`.
