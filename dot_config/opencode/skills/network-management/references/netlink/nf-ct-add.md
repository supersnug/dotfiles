# nf-ct-add

Creates kernel connection-tracking state. An entry describes the original and reply directions of a flow; creating one does not open a listening socket.

```sh
nf-ct-add --help
```

Use the installed help to identify the family, protocol, two tuples, zone and timeout for an **authorized state restore**. Compare those fields with the restore record and check [nf-ct-list](nf-ct-list.md) for an existing entry in the intended namespace before applying anything. After the restore, match both directions and the zone; allow for time elapsed when checking the timeout. If the entry already exists, reconcile it rather than retrying the add.
