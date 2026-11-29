# nfs-ls — verify directory listing on a known export

Use an NFS URL ending in a directory to check whether the userspace client can read its entries. No local mountpoint or root access is needed.

```sh
nfs-ls --summary nfs://files.example.org/projects/fixtures
```

Compare the entries with the expected fixtures. Listing tests directory access, not permission to open each file. If it fails, use [nfs-stat](nfs-stat.md) on a known entry to distinguish a listing restriction from a path or connection problem. A userspace result is not a substitute for testing the application's actual mount options. See `nfs-ls(1)`.
