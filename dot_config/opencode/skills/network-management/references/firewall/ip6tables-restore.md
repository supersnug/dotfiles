# ip6tables-restore / ip6tables-nft-restore — apply IPv6 compatibility files

These are nft dispatcher `restore6`. Select a verified IPv6 nf_tables save file, then use `ip6tables-restore --test CANDIDATE`. Check INPUT, OUTPUT and FORWARD policies and essential ICMPv6 before the change; a file can parse while causing neighbor discovery failures. Restore affects the tables described, normally flushing prior contents. `-T TABLE` limits scope; `--noflush` can still rebuild declared user chains.

For an authorized change with a console recovery path, `ip6tables-restore CANDIDATE` applies the runtime file. Alternatively use [ip6tables-apply](ip6tables-apply.md) with independent confirmation. Re-inspect IPv6 rules and check a new IPv6 connection. The unit uses `/etc/iptables/ip6tables.rules` for boot; changing that file and changing the kernel are separate operations. Keep a known-good matching save for recovery.

Local references: `man ip6tables-restore`, `/usr/lib/systemd/system/ip6tables.service`.
