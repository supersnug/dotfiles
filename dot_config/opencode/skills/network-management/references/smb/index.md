# SMB file service clients and helpers

For an access denial, start with the known UNC (`//server/share`) and an object that the affected user should be able to read. Test that identity with [smbclient](smbclient.md). If the direct client succeeds but the application's mounted path fails, check the kernel mount's source, security flavor, session identity and ACL mapping. The client tools here do not start an SMB file server.

Examples use `files.example.org`, share `projects`, file `health.txt` and an existing `/mnt/projects` mountpoint. Substitute the authorized service and test fixture. Kerberos examples assume a current user ticket and a DNS name matching the service principal. Use the application's local prompt for passwords; never embed secrets in command arguments, URIs or logs. Use [desktop authorization](../../SKILL.md) for local root-only actions. Root on the client does not confer administrator rights on the server.

**Kernel CIFS client (`cifs-utils`)**

- [mount.cifs](mount.cifs.md) — mount a share via the Linux client.
- [mount.smb3](mount.smb3.md) — select the SMB3 filesystem type.
- [cifs.upcall](cifs.upcall.md) — obtain Kerberos session credentials.
- [cifscreds](cifscreds.md) — per-login credentials on multiuser mounts.
- [cifs.idmap](cifs.idmap.md) — map security identifiers to local IDs.
- [getcifsacl](getcifsacl.md) — read the security descriptor of a mounted file.
- [setcifsacl](setcifsacl.md) — change a single mounted object's ACL.
- [smbinfo](smbinfo.md) — query SMB-specific object and volume information.
- [smb2-quota](smb2-quota.md) — read volume quota data through a mount.

**Samba userspace clients (`smbclient` package)**

- [smbclient](smbclient.md) — test a share or work interactively.
- [smbget](smbget.md) — download a selected file by SMB URL.
- [smbcacls](smbcacls.md) — query ACLs directly over SMB.
- [smbcquotas](smbcquotas.md) — query remote quota and enforcement settings.
- [net](net.md) — verify Samba domain membership.
- [rpcclient](rpcclient.md) — query a known server's MS-RPC endpoint.
- [nmblookup](nmblookup.md) — verify one WINS/NetBIOS name.
- [smbtree](smbtree.md) — interpret legacy browse lists.
- [smbtar](smbtar.md) — understand a legacy archive job.
- [smbspool](smbspool.md) — diagnose the CUPS SMB print backend.
