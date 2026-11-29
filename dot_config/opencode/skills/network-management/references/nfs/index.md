# NFS and ONC RPC

Start on the side reporting the fault. On a client, `findmnt -M /mnt/projects` confirms the exact mount; `nfsstat -m` shows negotiated options. On the server, compare the active export with the client address, export path and `sec=` flavor. A successful mount does not grant the caller read or write access to every file.

Examples use `files.example.org`, `/projects` (client-visible NFSv4 path), `/srv/projects` (server path) and `/mnt/projects` (existing client mountpoint). Substitute values for the service you administer. Run user-access tests in the affected login. For root-only checks or approved changes, use desktop `pkexec` as in the [root skill](../../SKILL.md).

**Mount and identity**

- [mount.nfs](mount.nfs.md) — select versions and security options.
- [mount.nfs4](mount.nfs4.md) — legacy NFSv4 filesystem type.
- [umount.nfs / umount.nfs4](umount.nfs.md) — release a client mount.
- [rpc.gssd](rpc.gssd.md) — client Kerberos security contexts.
- [nfsidmap](nfsidmap.md) — client name-mapping upcall and effective domain.
- [rpc.idmapd](rpc.idmapd.md) — server-side name mapper and client fallback.
- [nfsrahead](nfsrahead.md) — udev readahead policy.

**Userspace clients without a mount** (`libnfs` package)

- [nfs-stat](nfs-stat.md) — check metadata of one remote object.
- [nfs-ls](nfs-ls.md) — read entries in a known directory.
- [nfs-cat](nfs-cat.md) — stream a known file.
- [nfs-cp](nfs-cp.md) — copy one file to or from an export.

**Exports and kernel server**

- [exportfs](exportfs.md) — active export rules.
- [nfsconf](nfsconf.md) — read effective daemon configuration.
- [rpc.nfsd](rpc.nfsd.md) — userspace setup of kernel service threads.
- [nfsdctl](nfsdctl.md) — kernel listeners, threads and versions.
- [rpc.mountd](rpc.mountd.md) — export authorization and the legacy MOUNT protocol.
- [nfsv4.exportd](nfsv4.exportd.md) — export authorization for the v4-only service.
- [fsidd](fsidd.md) — stable filesystem IDs for re-exports.
- [nfsref](nfsref.md) — NFSv4 junctions.
- [nfs-fh-verify](nfs-fh-verify.md) — offline signed-filehandle verification.

**Recovery, registration and diagnostics**

- [rpcbind](rpcbind.md) — RPC address registry daemon.
- [rpcinfo](rpcinfo.md) — check an expected RPC service.
- [showmount](showmount.md) — query MOUNT exports on a known server.
- [rpc.statd](rpc.statd.md) — receive NFSv3 lock-recovery notifications.
- [start-statd](start-statd.md) — mount-time launcher for statd.
- [sm-notify](sm-notify.md) — send local reboot notifications.
- [nfsdcld](nfsdcld.md) — durable NFSv4 client recovery state.
- [nfsdclddb](nfsdclddb.md) — inspect the recovery database schema and epochs.
- [nfsdclnts](nfsdclnts.md) — current kernel client state.
- [nfsstat](nfsstat.md) — client/server counters.
- [mountstats](mountstats.md) — RPC and transport statistics for a mount.
- [nfsiostat](nfsiostat.md) — interval latency and retransmissions.
- [rpcctl](rpcctl.md) — client transport objects in sysfs.
- [rpcdebug](rpcdebug.md) — inspect kernel debugging flags.
- [nfsd-iomode-advisor](nfsd-iomode-advisor.md) — assess server I/O policy.

Package ownership: `rpcbind` supplies `rpcbind` and `rpcinfo`; `libnfs` supplies the four userspace clients; `nfs-utils` supplies the remaining commands. The separate `nfsidmap` package supplies the mapping library, plugins and `/etc/idmapd.conf`, with no executable under `/usr/bin`.
