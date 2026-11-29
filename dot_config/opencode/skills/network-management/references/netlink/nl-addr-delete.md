# nl-addr-delete

Removes addresses matching a filter. The device alone may match every address assigned to it, and this utility does not prompt by default.

```sh
nl-addr-delete --help
```

Set `dev` and `prefix` to the intended interface and full local address/prefix. Preview with `nl-addr-list --dev="$dev" --local="$prefix" --details`. Require one exact match; check whether the management session uses that address. For an approved removal keep those selectors and use `--interactive` without `--yes`. Repeat the preview afterward, then list all addresses on the link to confirm the others remain.
