# nfsdcld — retain NFSv4 recovery state

On the server, this daemon records client identities on stable storage so the kernel can decide which clients may reclaim state after reboot. It is not an NFS mount client.

```sh
systemctl show nfsdcld.service -p ActiveState -p Result
nfsconf --get nfsdcld storagedir
systemctl cat nfsdcld.service
```

With no override the store is `/var/lib/nfs/nfsdcld`. For recurring recovery failures, verify that the intended storage survives reboot and the unit's rpc_pipefs dependency is present. Check the database summary via [nfsdclddb](nfsdclddb.md); deleting it would discard recovery history. See `nfsdcld(8)`.
