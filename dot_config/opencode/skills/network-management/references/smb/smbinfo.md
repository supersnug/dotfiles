# smbinfo — query file and volume information through SMB

For a file on an active kernel SMB mount, ask for a specific information class rather than a generic debug dump:

```sh
smbinfo filebasicinfo /mnt/projects/health.txt
smbinfo filefsfullsizeinfo /mnt/projects/health.txt
```

The first returns file timestamps and attributes; the second describes capacity on the containing filesystem. Capacity is distinct from the user's quota. If the operation is unsupported, check the negotiated dialect and whether the client kernel/server implement the query before inferring a file permission problem. Use [smb2-quota](smb2-quota.md) for quota information. See `smbinfo(1)`.
