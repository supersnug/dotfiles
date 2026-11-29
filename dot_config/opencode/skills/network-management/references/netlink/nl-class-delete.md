# nl-class-delete

Deletes matching scheduling classes from a specific device. `--id` identifies the class; `--parent` identifies its parent, which is a different handle.

```sh
nl-class-delete --help
```

On the approved `dev`, preview with `nl-class-list --dev="$dev" --parent="$parent" --id="$classid" --details` using recorded handles. Inspect the qdisc tree for child classes, leaf qdiscs and filters referring to this class; removing it can invalidate their configuration. If removal is approved, retain the exact selectors and enable `--interactive`. Verify the parent still exists and only the intended class is gone.
