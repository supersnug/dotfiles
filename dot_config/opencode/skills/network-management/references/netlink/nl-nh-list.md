# nl-nh-list

Lists kernel nexthop objects, which routes can reference by ID. Use:

```sh
nl-nh-list --details
```

Correlate the ID with `nhid` in `ip -details route show` and, for a group, inspect the member IDs with `ip nexthop show`. Many routes carry an inline gateway/device and have no separate nexthop object; an empty dump does not imply there is no gateway. In libnl 3.12.0 the usage mentions link filters, but the implementation dumps the entire nexthop cache. Do not rely on `--name` to restrict the output.
