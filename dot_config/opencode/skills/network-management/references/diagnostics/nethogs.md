# nethogs — identify which local process is transferring data

Choose the interface carrying your application's traffic (see [ip route get](../iproute/ip.md)). Sample it while the transfer is active:

```sh
nethogs -t -d 1 -c 5 "$ifname"
```

Trace mode (`-t`) prints five updates (`-c 5`) at one-second intervals (`-d 1`); the default columns after the process identifier are sent and received rates in KB/s. An unknown process means NetHogs could not match that traffic to a local process; short-lived connections can disappear before attribution.

Live attribution needs packet capture and access to process information. If access is denied, follow the [desktop authorization instructions](../../SKILL.md#authentication) for this command. Output can identify users, program paths and peers; report only the relevant process and rates. For interface totals without process attribution, see [nload](nload.md). `man nethogs`.
