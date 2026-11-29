# ip6tables-apply — timed IPv6 update with confirmation

`ip6tables-apply` is a symlink to `iptables-apply`, but the invoked name changes the behavior: the script runs `ip6tables-save` and `ip6tables-restore`, and its default input is `/etc/iptables/ip6tables.rules`. On this installation those are nft-compatible IPv6, not legacy. An IPv4 session remaining open proves nothing about the new IPv6 policy.

Review the full candidate and run `ip6tables-restore --test CANDIDATE`. With a separate working console, run the specifically authorized `ip6tables-apply -t 60 CANDIDATE` interactively. Test a **fresh IPv6** connection during confirmation, including any required routed path. On timeout or refusal, it attempts to restore its saved IPv6 tables. Check the result with `ip6tables-save`; do not simply rerun after an uncertain outcome. This does not undo changes outside that view or guarantee removal of previously absent tables.

For a dual-stack rollout validate each family independently; the two trials are not one transaction. As with [IPv4 apply](iptables-apply.md), `-w` is an additional persistent file write, and the script may invoke a legacy fail2ban init hook if present.

Local references: `man ip6tables-apply`, `/usr/bin/iptables-apply`.
