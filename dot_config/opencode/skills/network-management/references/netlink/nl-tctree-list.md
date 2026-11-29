# nl-tctree-list

Display the traffic-control hierarchy across links. The tree is useful when you know a handle but need to identify its parent:

```sh
nl-tctree-list --format=brief
```

Read from the device through qdisc and class branches; do not assume equal handles on different links denote the same object. Use `--format=details` for expanded fields. For a second, device-scoped view try `nl-qdisc-list --dev="$dev" --recursive`, then `nl-cls-list` for filters at the parent of interest.
