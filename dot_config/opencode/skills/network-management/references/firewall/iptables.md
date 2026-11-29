# iptables / iptables-nft — IPv4 compatibility rules

Here `/usr/bin/iptables` and `/usr/bin/iptables-nft` dispatch to the same nf_tables IPv4 frontend (`main4` in `xtables-nft-multi`). `iptables --version` should say `(nf_tables)`. An `iptables-legacy` listing is a different ruleset. Check `nft list tables` first: compatibility listing can initialize a missing default table and chains. For an existing owned table:

```sh
iptables -t filter -S
iptables -t filter -L INPUT -n -v -x --line-numbers
```

`-S` shows policy, chain definitions and rules in traversal order. Use the second form for exact packet/byte counts without DNS lookups; do not combine inspection with `-Z`, which zeroes counters. INPUT covers traffic to the local host, FORWARD routed traffic, OUTPUT locally generated traffic. Check jumps and the chain policy before concluding that a service is blocked. A successful `-C CHAIN RULE_SPEC` tests presence of an exact rule, not whether an earlier rule wins.

Only manage tables assigned to this frontend. `-A` appends; it cannot override an earlier terminating drop. For an approved change preserve [save output](iptables-save.md), review the ordering in a complete candidate, and prefer [apply with rollback](iptables-apply.md) for access-sensitive changes. Do not insert native nft expressions into an xtables-managed table; the frontend may be unable to represent it.

Local references: `man iptables`, `man iptables-extensions`, `man xtables-nft`.
