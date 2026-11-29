# arptables / arptables-nft — ARP filtering

Both names invoke the nf_tables ARP frontend. `arptables --version` identifies the backend. Discover tables with `nft list tables` first; a compatibility listing can initialize its default table and chains. Use `arptables -L -n -v` on an existing table to inspect policies and ordered ARP rules without hostname lookup. Check direction, opcode (request/reply), protocol and hardware address matches. ARP resolves IPv4 neighbors on a local link; IPv6 neighbor discovery uses ICMPv6, not this table.

If IPv4 connectivity fails before any application traffic reaches INPUT, compare neighbor state with ARP rules and counters. A matching reply can be blocked even if IP-layer rules allow the application. Don't loosen all ARP filtering to test one address. Before a scoped edit capture [arptables-save](arptables-save.md); use the corresponding [ARP restore](arptables-restore.md), not iptables-restore.

Local references: `man arptables-nft`, `man arptables-nft-save`, `/usr/lib/systemd/system/arptables.service`.
