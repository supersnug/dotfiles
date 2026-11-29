# umount.nfs / umount.nfs4 — release an NFS mount

The generic `umount` selects the helper by filesystem type. Operate on the exact mountpoint in the namespace that mounted it. First stop applications using it, finish writes and leave any shell working directory beneath it.

```sh
findmnt -M /mnt/projects -o TARGET,SOURCE,FSTYPE
/usr/bin/pkexec --disable-internal-agent /usr/bin/umount /mnt/projects
findmnt -M /mnt/projects
```

No exact match after success means the mount is gone. If busy, check for nested mounts with `findmnt -R /mnt/projects` and arrange for users of the tree to release it. Lazy detachment hides the mount before references are released; it does not establish that writes completed. See `umount.nfs(8)`.
