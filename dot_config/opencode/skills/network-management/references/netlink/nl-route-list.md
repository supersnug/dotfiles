# nl-route-list

Dump configured routes, restricting by table and family when investigating a missing entry:

```sh
nl-route-list --family=inet --table=local --format=details
```

The `local` table contains routes for local delivery (and can include broadcast routes); use `--table=main` to inspect the usual unicast routes. Read the prefix length and next hop together: a default route and a more specific route can legitimately coexist. A listing shows candidates. Use [nl-route-get](nl-route-get.md) for a destination lookup and [nl-rule-list](nl-rule-list.md) to see how tables are selected.
