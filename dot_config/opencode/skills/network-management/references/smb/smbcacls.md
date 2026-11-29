# smbcacls — query a security descriptor without mounting

Give the share and the path within that share as separate arguments. With a current ticket for an account that can read the descriptor:

```sh
smbcacls //files.example.org/projects health.txt --numeric --use-kerberos=required
smbcacls //files.example.org/projects health.txt --maximum-access --use-kerberos=required
```

The first reports identifiers without name conversion. The second asks about maximum access for the authenticated caller, not every member of a listed group. Compare the affected user's result with the descriptor and share policy. `--set` replaces the ACL; it is not needed to diagnose a denied read. See `smbcacls(1)`.
