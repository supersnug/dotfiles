# genl-ctrl-list

Use `genl-ctrl-list` to ask the kernel which Generic Netlink families are registered. This is useful when a client says its family is unavailable.

```sh
genl-ctrl-list --details
```

Find the **family name** first. The version is the family interface version; a `grp` line is a multicast group and an `op` line is an operation. `has-dump` indicates dump support; `admin-perm` on an operation means listing the family does not necessarily authorize calling it. Rediscover numeric IDs rather than carrying them between boots. See `man 8 genl-ctrl-list` for the flag definitions.
