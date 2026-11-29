# cifs.idmap — translate SMB SIDs into Unix IDs

On a `cifsacl` mount, the kernel can invoke `request-key` to map owner/group SIDs. This helper loads a site-selected plugin; this installation ships the winbind-backed `idmapwb.so`. Check the configured path before diagnosing a surprising `ls -ln` owner:

```sh
cat /etc/request-key.d/cifs.idmap.conf
readlink -e /etc/cifs-utils/idmap-plugin
getcifsacl -r /mnt/projects/health.txt
```

If the plugin cannot be resolved or the mapping backend is unavailable, fallback mount UID/GID values may appear. Compare the raw owner SID with the intended directory identity before changing an ACL. Correctly translating a SID does not authenticate a user. See `cifs.idmap(8)` and `idmapwb(8)`.
