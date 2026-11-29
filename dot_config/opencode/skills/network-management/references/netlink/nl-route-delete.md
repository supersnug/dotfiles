# nl-route-delete

Deletes matching routes. Omitting the table or prefix can broaden the selection well beyond one route.

```sh
nl-route-delete --help
```

Preview with `nl-route-list --table="$table" --dst="$prefix" --format=details`. Check metric/priority, next hop and protocol; two rows can serve the same prefix. Record the old route and test whether current management traffic depends on it. For an approved deletion retain the full identifying filter with `--interactive`; never use an empty match as a trial run. Verify the exact entry is gone and recheck the selected route to the intended destination.
