# nl-addr-list

Inspect addresses actually assigned to a device, including prefix and scope. To check the IPv4 loopback configuration:

```sh
nl-addr-list --dev=lo --family=inet --details
```

A local address is the host's end of the assignment; a peer field, when present, is the far end of a point-to-point link. For IPv6 use `--family=inet6` and check preferred versus valid lifetime: a deprecated address can still be valid. If the filter is empty, check link existence with `nl-link-list --name=lo`.
