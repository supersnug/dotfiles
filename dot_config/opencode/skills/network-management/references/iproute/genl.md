# genl — check generic netlink family registration

```sh
genl ctrl list
genl ctrl get name nlctrl
```

The generic netlink controller reports registered families, versions, operations and multicast groups. If a subsystem tool reports a missing family, look for its exact name here. Numeric family IDs are assigned at runtime; do not copy one from another boot. A listed family means the kernel advertises the interface, not that a matching physical device or a particular operation is available.

`genl ctrl monitor` watches subsequent controller notifications until Ctrl-C; it is not a packet capture. For routing notifications use `ip monitor`. Source: `man genl`.
