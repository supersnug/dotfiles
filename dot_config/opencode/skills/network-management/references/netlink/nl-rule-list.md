# nl-rule-list

Inspect the routing policy database when two applications or source addresses appear to choose different paths:

```sh
nl-rule-list --family=inet --format=details
```

Read rules in priority order (lower number first). Check the source, destination or mark selector before looking up the referenced table with [nl-route-list](nl-route-list.md). A matching table-lookup rule may fall through if that table has no applicable route. Repeat with `--family=inet6` for IPv6; IPv4 rules do not describe both families.
