# nf-exp-list

List pending related-connection expectations rather than established conntrack entries. Example filter for a local review:

```sh
nf-exp-list --family=inet --expect-proto=tcp --format=details
```

The master tuple identifies the existing connection; the expected tuple describes the anticipated one. Check the helper and timeout when investigating a record that disappears between reads. A successful empty dump can be normal even with many active connections. Compare with [nf-ct-list](nf-ct-list.md); a permission error on either query leaves that table unknown.
