# xtables-nft-multi — nf_tables compatibility dispatcher

The installed symlinks select different programs by basename even though they point at a single executable. Alternatively the first argument selects the frontend: `xtables-nft-multi main4 --version` identifies the IPv4 nft frontend without listing live state. Running the dispatcher without a subcommand prints its valid names and an error. For actual administration prefer the named frontend so audit and privilege requests are unambiguous.

| Role | Accepted dispatcher names on this build |
|---|---|
| IPv4 manage / save / restore | `iptables`, `iptables-nft`, `main4`; `iptables-save`, `iptables-nft-save`, `save4`; `iptables-restore`, `iptables-nft-restore`, `restore4` |
| IPv6 manage / save / restore | `ip6tables`, `ip6tables-nft`, `main6`; `ip6tables-save`, `ip6tables-nft-save`, `save6`; `ip6tables-restore`, `ip6tables-nft-restore`, `restore6` |
| ARP | `arptables`, `arptables-nft`, `arptables-save`, `arptables-nft-save`, `arptables-restore`, `arptables-nft-restore` |
| Bridge | `ebtables`, `ebtables-nft`, `ebtables-save`, `ebtables-nft-save`, `ebtables-restore`, `ebtables-nft-restore` |
| Translators | `iptables-translate`, `ip6tables-translate`, `iptables-restore-translate`, `ip6tables-restore-translate`, `arptables-translate`, `ebtables-translate` |
| Other | `iptables-xml`, `xml`, `xtables-monitor` |

`main4` and similar short names are dispatcher arguments, not installed standalone executables. `iptables-apply` and `ip6tables-apply` are a separate script and invocation name. See the [behavior index](index.md) for each frontend.

Local evidence: `xtables-nft-multi` usage, `/usr/bin` symlink targets, `man xtables-nft`.
