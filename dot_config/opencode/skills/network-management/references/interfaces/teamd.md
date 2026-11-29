# teamd — locate the owner of a teamed link

`teamd` controls a Linux **team** device via a configured runner; kernel bonding has a different driver and control interface. Inspect `ip -d link show dev "$team"` and `nmcli connection show --active` first. An installed `libteam` package does not imply any interface uses it.

For an existing team, `teamd -e -t "$team"` checks for a daemon instance (access to its runtime directory may be required). Use [teamdctl](teamdctl.md) for the live runner and ports. If no daemon is reachable, inspect the owning manager's journal and the service/config that started it. Do not run a second `teamd`, take over the device, or kill the first instance to query its settings. A team has carrier only insofar as its runner and port selection allow it; check the physical members separately with [ethtool](ethtool.md). `man teamd`, `man teamd.conf`.
