# ip6tables / ip6tables-nft — IPv6 compatibility rules

These are the nf_tables IPv6 frontend; the short dispatch name is `main6` under `xtables-nft-multi`. Inspect `ip6tables --version`; for a known existing table use `ip6tables -t filter -S` and `ip6tables -t filter -L INPUT -n -v -x --line-numbers`. Use `nft list tables` for initial discovery because compatibility listing can create its missing default chains. IPv4 rules in `iptables` do not represent this family. Native `inet` chains can also govern the traffic.

For a dual-stack service compare the IPv6 policy, user-chain jumps, protocol and counters with the IPv4 configuration. Verify required ICMPv6 functions, especially neighbor discovery and path MTU signaling; treating all ICMPv6 like optional echo requests can break an otherwise correct service rule. When checking a forwarded workload inspect FORWARD rather than assuming INPUT applies.

Use [ip6tables-save](ip6tables-save.md) and [ip6tables-apply](ip6tables-apply.md) for an owned IPv6 change. Verify over a genuinely IPv6 connection: an application succeeding over IPv4 fallback does not validate this ruleset.

Local references: `man ip6tables`, `man iptables-extensions`, `man xtables-nft`.
