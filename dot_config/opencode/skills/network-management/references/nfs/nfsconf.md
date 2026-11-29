# nfsconf — read a specific NFS configuration value

Use this parser when the value a daemon receives might differ from the line in the main file. For the server thread setting:

```sh
nfsconf --isset nfsd threads
nfsconf --get nfsd threads
```

`--isset` reports presence by exit status. An absent setting means the daemon can use a default; it does not mean zero threads. Compare an explicit value with [nfsdctl](nfsdctl.md)'s running thread count. `--get` reads configuration, not kernel state; `--set` edits configuration and is unnecessary for diagnosis. See `nfsconf(8)` and `nfs.conf(5)`.
