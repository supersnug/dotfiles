# iptables-legacy — IPv4 rules on the legacy backend

Use `iptables-legacy --version` to identify `(legacy)`. `iptables-legacy -t filter -S INPUT` shows the old IPv4 filter chain, which `nft list ruleset` cannot export. Compare with the nft frontend when diagnosing remnants of a migration; both frameworks can affect traffic. Do not infer legacy ownership from the fact that the program is installed.

The legacy backend uses a read/modify/replace interface and an xtables userspace lock. If another operation holds the lock, determine the writer; `-w SECONDS` bounds a wait. A lock does not reserve the table between two independent commands. Avoid competing writers, and never remove the lock file as a fix. Before edits record [legacy save output](iptables-legacy-save.md); restore through [the legacy frontend](iptables-legacy-restore.md). The packaged unsuffixed `iptables.service` does not select legacy.

Local references: `man xtables-legacy`, `man iptables`, `/usr/lib/systemd/system/iptables.service`.
