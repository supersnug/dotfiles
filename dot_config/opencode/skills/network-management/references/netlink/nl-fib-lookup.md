# nl-fib-lookup

Query the kernel's IPv4 forwarding information base through `NETLINK_FIB_LOOKUP`. For example, table **255** is the local table:

```sh
nl-fib-lookup --table 255 127.0.0.1
```

Use a numeric table ID: this utility parses the argument as an integer. A result describes a lookup for the supplied address and lookup parameters; it does not send a packet to the destination. Check `nl-route-list --table=local` for configured routes. If the dedicated lookup protocol is unsupported or access is denied, `ip -4 route get 127.0.0.1` is an independent way to check the kernel's normal route decision.
