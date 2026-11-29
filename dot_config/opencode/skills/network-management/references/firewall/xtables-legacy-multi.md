# xtables-legacy-multi — old xtables backend dispatcher

`xtables-legacy-multi main4 --version` reports the legacy frontend. The dispatcher accepts generic *arguments* such as `iptables` even though the standalone `/usr/bin/iptables` symlink selects nf_tables. Check the full invocation recorded in a script before interpreting an old snapshot.

| Role | Accepted names |
|---|---|
| IPv4 administration | `iptables`, `main4`, `iptables-legacy` |
| IPv4 export / import | `iptables-save`, `save4`, `iptables-legacy-save`; `iptables-restore`, `restore4`, `iptables-legacy-restore` |
| IPv6 administration | `ip6tables`, `main6`, `ip6tables-legacy` |
| IPv6 export / import | `ip6tables-save`, `save6`, `ip6tables-legacy-save`; `ip6tables-restore`, `restore6`, `ip6tables-legacy-restore` |
| Offline XML conversion | `iptables-xml`, `xml` |

There is no ARP/bridge frontend, rule translator or event monitor in this dispatcher. Use the explicit `-legacy` executable for a specifically authorized legacy operation. See the [index](index.md) for the save and restore pages for each family.

Local evidence: `xtables-legacy-multi` usage, `man xtables-legacy`.
