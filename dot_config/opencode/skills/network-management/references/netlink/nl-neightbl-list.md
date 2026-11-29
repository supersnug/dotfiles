# nl-neightbl-list

Inspect the kernel's **neighbour tables** and their operating parameters, e.g. when investigating neighbour-cache pressure:

```sh
nl-neightbl-list --format=details
nl-neightbl-list --format=stats
```

Match the table name and any per-interface scope before comparing thresholds, timing parameters or statistics. Thresholds describe cache management, not counts of failed peers. Look for changes in allocation or garbage-collection counters across samples where reported. To inspect a particular neighbour and its state, use [nl-neigh-list](nl-neigh-list.md).
