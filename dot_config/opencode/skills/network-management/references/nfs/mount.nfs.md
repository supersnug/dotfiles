# mount.nfs — attach a client export

`mount -t nfs` calls this helper. Obtain the client-visible path and security flavor from the export owner; the v4 path is relative to the server's NFSv4 root. On a client provisioned for Kerberos, with a ticket and an empty mountpoint, an approved read-only mount looks like:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/mount -t nfs -o ro,vers=4.2,sec=krb5p files.example.org:/projects /mnt/projects
findmnt -M /mnt/projects -o TARGET,SOURCE,FSTYPE,OPTIONS
```

Check a known readable file as the intended user. A version mismatch calls for checking enabled server versions; a security flavor mismatch calls for checking export policy and [rpc.gssd](rpc.gssd.md). Keep `hard` retry semantics unless the application owner has assessed the data-integrity tradeoff. See `mount.nfs(8)` and `nfs(5)`.
