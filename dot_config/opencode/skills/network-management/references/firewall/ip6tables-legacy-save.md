# ip6tables-legacy-save — snapshot legacy IPv6

`ip6tables-legacy-save` (legacy dispatcher `save6`) exports the available IPv6 xtables tables. Keep its output separate from both nft IPv6 and legacy IPv4 dumps. A privileged read error is not evidence of an empty table. Check that the saved filter block and any expected additional tables end in `COMMIT`.

For comparing two snapshots of policy, leave out `-c`; for a counter investigation include it and record the sampling interval separately. Restore reviewed files only with [ip6tables-legacy-restore](ip6tables-legacy-restore.md); a successful export says nothing about which boot unit, if any, will reload them.

Local references: `man ip6tables-save`, `man xtables-legacy`.
