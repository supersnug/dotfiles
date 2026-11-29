# nfsidmap — diagnose NFSv4 owner-name translation

The kernel invokes this helper through request-key to translate `name@domain` and numeric IDs. If ownership unexpectedly displays as `nobody`, compare the effective domain at both ends and test lookup of the actual owner in the local account database:

```sh
nfsidmap -d
getent passwd "$(id -un)"
cat /etc/request-key.d/id_resolver.conf
```

Substitute the affected owner in the `getent` check. Check `/etc/idmapd.conf` and the configured name service before invalidating cached mappings. A correct mapping does not grant permissions or obtain a Kerberos ticket. See `nfsidmap(8)`, `idmapd.conf(5)` and [rpc.idmapd](rpc.idmapd.md).
