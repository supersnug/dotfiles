# nl-cls-list

Inspect classifiers attached at a specific traffic-control parent. For filters attached to the root on loopback:

```sh
nl-cls-list --dev=lo --parent=root --details
```

Read priority, protocol, kind and handle together to identify a filter. An empty root listing does not exclude filters at other parents. Find the actual parent with `nl-qdisc-list --dev=lo --recursive`, then repeat the query there. Use `--stats` for counters where the classifier exposes them.
