# nfsref — inspect an NFSv4 referral

A referral is a directory on the exporting server whose junction metadata redirects NFSv4 clients to another server and export. Inspect a known junction on the server's **local** filesystem:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/nfsref lookup /srv/projects/archive
```

Compare the server/export pair to the approved destination. Then check that destination's export and client access policy; successful lookup only confirms local junction metadata. Adding a junction hides existing directory contents from NFS clients; removing it makes them visible again. Both operations flush the export cache. See `nfsref(8)`.
