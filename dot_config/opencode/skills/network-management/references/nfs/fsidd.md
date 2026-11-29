# fsidd — preserve IDs for re-exported filesystems

When a server exports an NFS mount onward, `reexport=auto-fsidnum` can allocate a stable numeric ID. `predefined-fsidnum` looks up an existing assignment. `fsidd` serves these mappings locally; a client having mount trouble does not need its own copy of this daemon.

```sh
systemctl cat fsidd.service
systemctl show fsidd.service -p ActiveState -p Result
man 5 exports
```

If the re-export broke after a move, compare export paths and confirm the server retained its FSID database (`/var/lib/nfs/reexpdb.sqlite3` by default). Generating new IDs can invalidate existing filehandles. Review the `reexport=` restrictions in `exports(5)` before mixing with manually assigned numeric IDs.
