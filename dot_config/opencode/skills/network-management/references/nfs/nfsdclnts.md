# nfsdclnts — verify current NFSv4 client state

For a lock-recovery incident, analyze the affected client's state **only**. On this server the installed utility can also parse an administrator-provided copy of that client's `states` file, with the matching `info` file alongside it:

```sh
nfsdclnts --type lock --clientinfo --file ./recovery-case/states
```

The original pair comes from one `/proc/fs/nfsd/clients/<id>/` directory. `--clientinfo` adds client ID and version to each matching state row; it does not restrict output to client metadata. No lock row means no matching recorded lock in that snapshot, not that the client was disconnected. For persistent reboot epochs rather than kernel state, use [nfsdclddb](nfsdclddb.md). See `nfsdclnts(8)`.
