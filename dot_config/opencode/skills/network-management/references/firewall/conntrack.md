# conntrack — inspect a tracked flow and its NAT mapping

`conntrack` queries kernel state directly; it does not need [conntrackd](conntrackd.md). Run in the namespace that tracks the connection. Set the client, service address and TCP port as they appear in the **original** direction before translation:

```sh
conntrack -L -f ipv4 -p tcp -s "$client_ip" -d "$service_ip" --dport "$service_port"
conntrack -E -p tcp -s "$client_ip" -d "$service_ip" --dport "$service_port" -o timestamp
```

Use `-f ipv6` for an IPv6 listing. The first `src/dst/sport/dport` tuple describes the original direction; the second describes the expected reply. Compare the original destination with the reply source for destination NAT, or the original source with the reply destination for source NAT. `[UNREPLIED]` means no reply has been seen by this tracker. An entry alone does not show which firewall rule accepted a packet or whether the application received it.

The event monitor observes future changes only. Start it before one expected connection and interrupt it afterwards. A missing entry can reflect expiry, an untracked flow or the wrong namespace. A permission error is not an empty table: these netlink reads generally require `CAP_NET_ADMIN` in the target namespace. For overall occupancy use `conntrack -C`; `conntrack -S` reads kernel statistics. Deleting entries or flushing the table can interrupt tracked sessions. `man conntrack`.
