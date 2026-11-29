# rpcdebug — check existing kernel debug flags

Inspect available flags and the active mask before attributing excessive kernel messages to NFS:

```sh
rpcdebug -vh
/usr/bin/pkexec --disable-internal-agent /usr/bin/rpcdebug -m nfs
/usr/bin/pkexec --disable-internal-agent /usr/bin/rpcdebug -m nfsd
```

`nfs` selects the client and `nfsd` the server; `nlm` and `rpc` have separate masks. A query without `-s` or `-c` leaves these unchanged. If a prior investigation enabled flags, identify the exact additions before restoring the original mask. Broad debug flags can fill the journal and disclose operational details. See `rpcdebug(8)`.
