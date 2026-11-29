# ibstatus — compact local InfiniBand port status

`ibstatus` is a shell script reading local driver-exposed port data. Run `ibstatus` to display the available ports; narrow with `ibstatus mlx5_0:1` using the actual adapter name. Unlike [ibstat](ibstat.md), the port selector in the script is `device:port` in one argument.

Read state, physical state, rate and link layer together. An empty result can mean that there is no local InfiniBand/RDMA port exposed to this environment; it does not diagnose the fabric. For driver identity and port capabilities use [ibv_devinfo](ibv_devinfo.md). `man ibstatus`.
