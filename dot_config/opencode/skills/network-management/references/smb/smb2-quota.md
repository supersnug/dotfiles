# smb2-quota — inspect volume quotas on a mounted share

Run under an account authorized to review quotas on the relevant volume. This client asks the kernel to issue an SMB query using an object already accessible through a mount:

```sh
findmnt -M /mnt/projects -o SOURCE,FSTYPE,OPTIONS
smb2-quota --tabular /mnt/projects/health.txt
```

Match the affected SID's usage, warning level and limit. A full volume and an individual quota limit produce different remedies. Unsupported query or insufficient rights does not mean quotas are disabled. For the current user's quota without a kernel mount, see [smbcquotas](smbcquotas.md). See `smb2-quota(1)`.
