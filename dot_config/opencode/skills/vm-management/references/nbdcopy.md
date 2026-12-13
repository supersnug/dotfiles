# nbdcopy — copy exported block contents to a raw file

Identify the export, its logical size, and whether its contents are stable using [nbdinfo](nbdinfo.md) and the VM's storage owner. Use an offline disk or consistent snapshot for a backup: a read-only client cannot stop another writer. Pick a **new** output path in a private directory with enough space for the full logical disk.

```sh
nbdcopy --progress --flush "$nbd_uri" "$new_raw"
stat -c '%s bytes' -- "$new_raw"
```

Source comes first. Reversing the operands can overwrite an export. The local output represents guest-visible blocks, not the original qcow2 container, snapshots or backing chain. Compare the resulting byte size with the exported size; if integrity matters, compare contents against the same stable source. After an interruption treat the file as partial. See `man nbdcopy`.
