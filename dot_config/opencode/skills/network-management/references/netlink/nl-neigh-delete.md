# nl-neigh-delete

Deletes matching neighbour-cache entries. Removing a permanent mapping has different consequences from evicting a dynamically learned entry.

```sh
nl-neigh-delete --help
```

Identify the intended neighbour with `nl-neigh-list --dev="$dev" --addr="$peer" --format=details`. Check the family, device and current mapping; do not approve a device-wide filter for a single-peer cleanup. Retain the exact selectors and request `--interactive` on the authorized removal. Check the listing afterward: a dynamic neighbour may be learned again once traffic uses it.
