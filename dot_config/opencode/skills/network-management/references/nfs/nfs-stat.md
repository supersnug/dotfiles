# nfs-stat — read attributes of a single remote object

`libnfs` supplies `nfs-stat` for file metadata. The similarly named `nfsstat` in `nfs-utils` reports system counters. The installed `nfs-stat` prints its usage when invoked without its single file argument.

```sh
nfs-stat nfs://files.example.org/projects/health.txt
```

Check the file type, size and owner against the expected fixture. This can succeed even where reading the file's contents is denied. If the object is visible but the application still fails, try the [read check](nfs-cat.md) as the same account, then verify the application is using the same export and security flavor.
