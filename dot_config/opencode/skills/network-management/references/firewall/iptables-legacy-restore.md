# iptables-legacy-restore — replace legacy IPv4 tables

Use `iptables-legacy-restore --test CANDIDATE` against a reviewed file from the legacy IPv4 backend. Confirm this is the writer's format and that the tables belong exclusively to it. This is legacy `restore4`; the nft dispatcher also has a `restore4` but targets a different kernel interface.

For an approved change, `iptables-legacy-restore CANDIDATE` normally flushes each table in scope before restoring. Legacy input has table-level `COMMIT` boundaries; a later failure need not undo an earlier commit. Re-list with `iptables-legacy-save` on error and restore the verified prior file through the same command if necessary. The installed `iptables-apply` calls unsuffixed restore and is not a legacy rollback mechanism. Use a tested independent console for access-changing legacy work.

Local references: `man iptables-restore`, `man xtables-legacy`, `/usr/bin/iptables-apply`.
