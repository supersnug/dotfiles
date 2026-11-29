# smbcquotas — check the connected user's remote quota

Use the UNC itself; this Samba client does not require a mounted filesystem. Start with the current user's record. An authorized quota administrator can additionally query defaults and enforcement:

```sh
smbcquotas //files.example.org/projects --use-kerberos=required
smbcquotas //files.example.org/projects --use-kerberos=required --fs
```

Compare the user's usage with their limit and the volume defaults. A warning threshold need not be an enforced limit. If the server refuses the filesystem query, verify quota support and delegated rights; do not conclude the share has free space. `--set` changes remote policy. See `smbcquotas(1)`.
