# ebtables / ebtables-nft — Ethernet bridge filtering

These names manage bridge-family nf_tables through the ebtables interface. First discover existing tables with `nft list tables`; compatibility listing can initialize an absent table and default chains. For an owned bridge table inspect `ebtables -t filter -L FORWARD --Lc` for frame counters and `ebtables -t filter -L FORWARD --Lx` for command-style output. `-t` precedes the command. Also inspect INPUT for frames destined for the bridge host and OUTPUT for locally originated frames; a routed IP FORWARD listing is not a substitute.

Read EtherType, ports of the bridge, jump target and fall-through policy. `CONTINUE` means keep evaluating; a match counter is not necessarily a final verdict. On the special BROUTING path target semantics differ from the ordinary filter table; consult the table description before interpreting a drop there. Back up the bridge view with [ebtables-save](ebtables-save.md), and coordinate with the manager creating the bridge.

Local references: `man ebtables-nft`, `man xtables-nft`.
