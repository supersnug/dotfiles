# ibv_devices — list adapters visible through userspace verbs

Run `ibv_devices` without arguments. The names and node GUIDs identify local RDMA devices available to libibverbs. Use the **device name** as the selector to [ibv_devinfo](ibv_devinfo.md); a verbs device name is not necessarily an IP interface name.

If the kernel's [rdma dev show](../iproute/rdma.md) lists an adapter but the application sees no verbs devices, compare its device-node visibility, permissions and userspace driver context. This inventory doesn't open a connection to a peer. `man ibv_devices`.
