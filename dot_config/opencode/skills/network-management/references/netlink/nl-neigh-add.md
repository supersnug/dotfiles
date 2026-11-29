# nl-neigh-add

Creates or updates a neighbour mapping for an IP destination on a specific link. This build's default neighbour state for an add is permanent.

```sh
nl-neigh-add --help
```

For authorized maintenance, verify the intended device, address and link-layer mapping against the network owner's inventory. Inspect `nl-neigh-list --dev="$dev" --addr="$peer" --format=details` first. Use `--create-only` if an existing mapping should stop the operation, or `--update-only` if absence should stop it. Re-read the same tuple and verify state as well as the link-layer address.
