# nl-route-add

Adds a route to a kernel routing table. Get the local syntax, including the single `--nexthop` argument's suboptions, from:

```sh
nl-route-add --help
```

For an authorized addition match the exact destination/prefix, family, table, priority and next hop to the change request. Preview existing entries with `nl-route-list --table="$table" --dst="$prefix" --format=details` and check the next-hop device is the intended link. Inspect [nl-rule-list](nl-rule-list.md) as well: a route in a table no rule selects may have no effect on ordinary lookups. Verify both the table entry and a representative `ip route get` after the change.
