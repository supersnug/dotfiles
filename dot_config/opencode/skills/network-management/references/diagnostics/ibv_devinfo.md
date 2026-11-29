# ibv_devinfo — query the capabilities of a local RDMA device

```sh
ibv_devinfo -l
ibv_devinfo -d mlx5_0 -i 1
```

Select an actual device/port from the first listing and [ibstat](ibstat.md). Read transport, firmware, port state, active MTU versus maximum MTU, and link layer. The maximum supported MTU is not a measurement of the IP path MTU. `-v` adds device-level resource limits if a verbs application reports allocation failure. If the device cannot be opened, check local verbs visibility rather than querying a remote node. `man ibv_devinfo`.
