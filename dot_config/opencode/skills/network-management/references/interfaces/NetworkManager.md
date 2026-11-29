# NetworkManager — determine who configures a link

Use `nmcli` for running state. `NetworkManager --print-config` is a separate read-only invocation: it assembles configuration files and exits; it does not report active profile settings. Compare the result with `systemctl cat NetworkManager.service` and `nmcli general status`. Do not launch a second daemon alongside systemd's instance.

Look under `/usr/lib/NetworkManager/conf.d/` for vendor snippets and `/etc/NetworkManager/conf.d/` for local overrides; use `man NetworkManager.conf` for precedence. This host's CachyOS settings select `dns=systemd-resolved`. Check the link in `resolvectl status` before concluding that a change to an NM profile reached the resolver. A saved keyfile under `/etc/NetworkManager/system-connections/` may contain credentials: query selected non-secret fields through nmcli instead of dumping it.

For one failed activation, identify its interface and profile UUID, then read the matching time interval in `journalctl -b -u NetworkManager --since "$start"`. Separate device discovery, carrier/association, DHCP, and DNS stages. `nmcli connection reload` rereads profile files; `nmcli general reload` is a daemon reload and has different effects. Neither is proof of a changed active connection. Verify with the [nmcli workflow](nmcli.md).
