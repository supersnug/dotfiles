# nl-cls-delete

Removes classifiers matching the supplied traffic-control selectors. Multiple classifiers can share a parent and protocol.

```sh
nl-cls-delete --help
```

Use `nl-cls-list --dev="$dev" --parent="$parent" --details` with the confirmed attachment point. Narrow the preview by protocol, priority, kind and handle until only the approved classifier matches. Use those selectors with `--interactive` for the authorized action. Repeat the parent listing and confirm adjacent filters still have the expected priorities; class and qdisc listings alone cannot verify removal.
