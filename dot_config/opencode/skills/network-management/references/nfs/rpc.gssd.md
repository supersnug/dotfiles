# rpc.gssd — establish client-side Kerberos contexts

For mounts using `sec=krb5`, `krb5i` or `krb5p`, this daemon services kernel requests via `rpc_pipefs`. A successful mount using a machine credential does not prove the affected user's ticket is current.

```sh
systemctl show rpc-gssd.service -p ActiveState -p Result
nfsstat -m
klist -s
```

Run `klist -s` in the affected login; it silently checks for a valid credential cache. If expired, renew through the site's login procedure. If valid, compare the mount's server name with the registered NFS service principal and check time synchronization. Keep keytab contents and ticket caches private. See `rpc.gssd(8)`.
