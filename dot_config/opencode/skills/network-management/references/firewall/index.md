# Firewall tools: choose the rule owner first

| What owns the configuration? | Inspect | Where changes survive boot |
|---|---|---|
| firewalld | `firewall-cmd --state`, then the relevant zone and policies | `/etc/firewalld` overrides packaged definitions in `/usr/lib/firewalld` |
| Native nftables | `nft list tables`, then the specific family and table | Packaged `nftables.service` reads `/etc/nftables.conf` and its includes |
| iptables compatibility tools | Check frontend **and backend** with `--version`; save each family separately | The corresponding service restores its configured rules file |

Use `systemctl cat UNIT` to check actual unit files and overrides; installation is not evidence of ownership. Network managers, container engines and virtual machine managers can add rules too. Multiple policies can act on the same packet. Use the owner's client for writes and use other views for diagnosis. A restore from a different view is not a rollback. UFW is explicitly outside this reference.

The examples use local CLI tools. For an exact authorized command requiring root, use `/usr/bin/pkexec --disable-internal-agent /usr/bin/TOOL` followed by its reviewed arguments; do not elevate the surrounding shell. Substitute actual approved values for uppercase placeholders. A candidate rules file passed to a privileged tool must be trusted, including its includes.

## Daemons and native administration

- [firewalld](firewalld.md) — daemon, ownership, unit and configuration layers.
- [firewall-cmd](firewall-cmd.md) — online runtime and permanent administration.
- [firewall-offline-cmd](firewall-offline-cmd.md) — permanent files with the daemon stopped.
- [check.sh](firewalld-schema-check.md) — packaged XML schema validator.
- [nft](nft.md) — native inspection, transactional edits, recovery and persistence.

## Connection tracking

- [conntrack](conntrack.md) — inspect a tracked flow, its NAT tuples or future events in one network namespace.
- [conntrackd](conntrackd.md) — read statistics from an existing state replication or statistics daemon.

## Compatibility entry points (package `iptables`)

Each row names the installed commands for that operation. Unsuffixed names here use nf_tables; `-legacy` is a separate kernel interface. ARP and bridge have no legacy binaries in this installation. For strictly passive discovery, start with `nft list tables`. As `man xtables-nft` demonstrates, even a compatibility `-L` on a fresh system can create its default table and chains.

| Action | IPv4 | IPv6 | ARP | Ethernet bridge |
|---|---|---|---|---|
| Inspect/manage | [iptables, iptables-nft](iptables.md) | [ip6tables, ip6tables-nft](ip6tables.md) | [arptables, arptables-nft](arptables.md) | [ebtables, ebtables-nft](ebtables.md) |
| Legacy manage | [iptables-legacy](iptables-legacy.md) | [ip6tables-legacy](ip6tables-legacy.md) | — | — |
| Export live state | [iptables-save, iptables-nft-save](iptables-save.md) | [ip6tables-save, ip6tables-nft-save](ip6tables-save.md) | [arptables-save, arptables-nft-save](arptables-save.md) | [ebtables-save, ebtables-nft-save](ebtables-save.md) |
| Legacy export | [iptables-legacy-save](iptables-legacy-save.md) | [ip6tables-legacy-save](ip6tables-legacy-save.md) | — | — |
| Restore | [iptables-restore, iptables-nft-restore](iptables-restore.md) | [ip6tables-restore, ip6tables-nft-restore](ip6tables-restore.md) | [arptables-restore, arptables-nft-restore](arptables-restore.md) | [ebtables-restore, ebtables-nft-restore](ebtables-restore.md) |
| Legacy restore | [iptables-legacy-restore](iptables-legacy-restore.md) | [ip6tables-legacy-restore](ip6tables-legacy-restore.md) | — | — |
| Apply with confirmation | [iptables-apply](iptables-apply.md) | [ip6tables-apply](ip6tables-apply.md) | — | — |
| Translate one command | [iptables-translate](iptables-translate.md) | [ip6tables-translate](ip6tables-translate.md) | [arptables-translate](arptables-translate.md) | [ebtables-translate](ebtables-translate.md) |
| Translate save file | [iptables-restore-translate](iptables-restore-translate.md) | [ip6tables-restore-translate](ip6tables-restore-translate.md) | — | — |

- [iptables-xml](iptables-xml.md) — offline report conversion; dispatcher alias `xml`.
- [xtables-monitor](xtables-monitor.md) — watch nf_tables compatibility events.
- [xtables-nft-multi](xtables-nft-multi.md) and [xtables-legacy-multi](xtables-legacy-multi.md) — dispatch by invocation name or first argument, including `main4`, `save4`, `restore4`, `main6`, `save6`, `restore6`, `xml`.
- [iptables-flush](iptables-flush.md) — packaged internal stop helper for the IPv4 and IPv6 services.
- [nfbpf_compile](nfbpf_compile.md) — offline classic BPF expression compiler.
- [nfnl_osf](nfnl_osf.md) — identify the packaged OS signature loader.

Local sources: `pacman -Ql firewalld nftables iptables`, `man firewalld`, `man nft`, `man xtables-nft`, `man xtables-legacy`, and `/usr/lib/systemd/system/`.
