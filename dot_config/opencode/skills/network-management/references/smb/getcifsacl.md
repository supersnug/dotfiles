# getcifsacl — read the remote descriptor through a mount

For one file on an existing Linux CIFS mount, compare the named and raw forms:

```sh
getcifsacl /mnt/projects/health.txt
getcifsacl -r /mnt/projects/health.txt
```

Read owner and group separately from the access-control entries (ACEs). Check whether an allow or deny ACE applies to the intended SID, its mask and inheritance flags. If raw SIDs look right but names do not, investigate [cifs.idmap](cifs.idmap.md). If access is denied despite a file grant, check the share-level policy and which identity owns the SMB session. See `getcifsacl(1)`.
