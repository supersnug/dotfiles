# iptables-restore / iptables-nft-restore — apply IPv4 compatibility files

These are nft dispatcher `restore4`. Input is save format, not shell commands: use `iptables-restore --test CANDIDATE` to parse and construct without committing. A clean test verifies that this backend accepts the file; it cannot prove a management connection will survive. Inspect table blocks, policies and rule order as well.

Default restore replaces previous contents of the respective tables. `-T filter` restricts the operation to that table. `--noflush` is not a general safe merge: declaring a user chain can rebuild it, and repeated appends can duplicate rules. Save prior state with the matching frontend, coordinate exclusive ownership and prefer [timed apply](iptables-apply.md) for remote access changes. For an approved local restore, `iptables-restore CANDIDATE` changes the live kernel; verify with `iptables -S` and fresh connections. Recheck after any error rather than assuming all tables reverted.

The packaged `iptables.service` reads `/etc/iptables/iptables.rules`; restoring any other file does not update that path. `-c` restores counts if present and intentionally retained.

Local references: `man iptables-restore`, `/usr/lib/systemd/system/iptables.service`.
