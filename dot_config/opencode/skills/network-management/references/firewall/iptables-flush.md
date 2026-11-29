# iptables-flush — internal service stop action

`/usr/lib/systemd/scripts/iptables-flush` is installed for `ExecStop` of `iptables.service`; the argument `6` selects `ip6tables.service` behavior. The script enumerates nft tables in family `ip` or `ip6`, constructs `/usr/share/iptables/empty-TABLE.rules` filenames and feeds their contents to the matching unsuffixed restore command. It is not equivalent to stopping a userspace watcher.

When investigating a sudden policy loss, inspect `systemctl cat iptables.service` (or its IPv6 counterpart), its journal and the relevant ruleset. Missing matching empty-template files or a restore error warrant an actual ruleset check rather than assumptions about what was removed. Do not invoke the helper or stop the unit to inspect state. Restore the approved policy with the identified owner.

Local source: `/usr/lib/systemd/scripts/iptables-flush` and `/usr/lib/systemd/system/{iptables,ip6tables}.service`.
