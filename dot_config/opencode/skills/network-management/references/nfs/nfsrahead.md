# nfsrahead — select client read-ahead at mount time

The installed udev rule passes a backing-device number to `nfsrahead` and assigns its result to `read_ahead_kb`. The helper expects a device number rather than a mountpoint. To see policy and the value in use:

```sh
cat /usr/lib/udev/rules.d/99-nfs.rules
nfsconf --get nfsrahead nfs4
dev=$(findmnt -n -M /mnt/projects -o MAJ:MIN) && cat "/sys/class/bdi/$dev/read_ahead_kb"
```

The `[nfsrahead]` section distinguishes `nfs`, `nfs4` and `default`; an absent override is different from a configured zero. Confirm the client mount and its kernel backing device before attributing slow reads to read-ahead. See `nfsrahead(5)` and [nfsiostat](nfsiostat.md).
