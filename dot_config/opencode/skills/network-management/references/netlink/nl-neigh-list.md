# nl-neigh-list

Read the local ARP/IPv6 neighbour cache without sending discovery traffic. To check for unresolved IPv4 neighbours already marked failed:

```sh
nl-neigh-list --family=inet --state=failed --format=details
```

Constrain by `--dev="$dev"` for a specific link. `STALE` is a cached mapping awaiting reachability confirmation and does not by itself mean failure. An off-link destination normally has no neighbour entry of its own: check its selected next-hop address instead. An empty failure list is not a reachability test.
