# nl-cls-add

Adds a traffic-control classifier at a scheduling parent. Classifiers choose how traffic is classified; a scheduling class itself is created with [nl-class-add](nl-class-add.md).

```sh
nl-cls-add --help
```

Before an approved classifier change, confirm the device and parent in the qdisc tree and inspect `nl-cls-list --dev="$dev" --parent="$parent" --details`. Record the intended priority, protocol, handle, classifier kind and destination class from the configuration. Check that class exists; a syntactically valid filter can still point to the wrong class. Re-read the same parent after the change and compare ordering as well as the new entry.
