# mount.nfs4 — interpret an older v4 mount declaration

The `nfs4` filesystem type selects NFSv4. Its helper is a link to `mount.nfs`; basename matters. Use this distinction when translating an inherited fstab entry to the current `nfs` type.

```sh
findmnt --fstab -t nfs4 -o SOURCE,TARGET,FSTYPE
nfsstat -m
```

The first command reads declarations; the second shows active mounts and the actual v4 minor version. An entry can exist without being mounted. For a new declaration, use `nfs` with the agreed `vers=` setting and preserve the original security and availability options. See [mount.nfs](mount.nfs.md), `mount.nfs(8)` and the NFSv4 subsection of `nfs(5)`.
