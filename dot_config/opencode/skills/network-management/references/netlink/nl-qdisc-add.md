# nl-qdisc-add

Attach a queueing discipline (qdisc) at a device's root or a specified parent. The shared installed manual distinguishes creation, update and replacement:

```sh
man 8 nl-qdisc-add
```

Identify the device and attachment point in `nl-qdisc-list --dev="$dev" --recursive`. Record the current kind, handle and children before considering an authorized change. `--update-only` requires an existing qdisc; `--replace` can displace the current one and its subtree. Check the owning network configuration for a way to restore that tree. Afterward compare the tree and use `nl-qdisc-list --dev="$dev" --stats` for queue behaviour.
