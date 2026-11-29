# How networking is managed on this host

This is a CachyOS host with pacman packages and systemd units. Use the configuration sources below to find the right control interface. Do not turn the current connection's name, address, Wi-Fi network, firewall zone or remote service into a default target.

| Owner | Local evidence | How to use it |
|---|---|---|
| NetworkManager | `NetworkManager.service`, `/etc/NetworkManager/NetworkManager.conf`, `/etc/NetworkManager/conf.d/`, `/usr/lib/NetworkManager/conf.d/` | `NetworkManager --print-config` shows the configuration assembled from files; `nmcli` queries what the running daemon manages. An externally configured bridge can appear in the device list without its lifecycle belonging to NetworkManager. |
| systemd-resolved | The `cachyos-settings` package supplies `/usr/lib/NetworkManager/conf.d/dns.conf` with `dns=systemd-resolved`. | NetworkManager can send per-link DNS to resolved. Check `resolvectl status`, `ls -l /etc/resolv.conf`, and the `hosts:` line in `/etc/nsswitch.conf`. Do not assume `/etc/resolv.conf` is a symlink to the stub or that every application uses resolved. |
| firewalld | `firewalld.service`; `/etc/firewalld/firewalld.conf` selects `FirewallBackend=nftables`. Packaged definitions are in `/usr/lib/firewalld/`; administrative ones in `/etc/firewalld/`. | Use firewalld to change zones/services it owns; inspect the resulting nftables rules when diagnosing packet handling. A bridge or container runtime may also own rules. A table present in the kernel is not authorization to rewrite it. |
| dnsmasq, named, Avahi | Separate DNS forwarder/DHCP, authoritative/recursive DNS and multicast discovery roles. `ss -lun` and `systemctl status UNIT` help locate a service. | Check the process/unit and its **actual config path**; a helper started by another manager need not use `/etc/dnsmasq.conf`. Do not start a second daemon to fix one client lookup. |
| Linux network stack | iproute2, ethtool, iw, rfkill, libnl; `/sys/class/net/` | Query the same namespace as the application. Use counters, link flags, route selection and actual socket bindings to distinguish a manager's intended state from kernel behavior. |

Read just what the question needs. `systemctl is-active NetworkManager systemd-resolved firewalld` checks runtime, whereas `systemctl is-enabled` checks boot configuration. `journalctl -b -u NetworkManager --since '10 minutes ago'` narrows failures to one unit and attempt.

### Which component owns DNS on this machine?

There are three separate decisions:

1. **Who supplies the upstreams?** The effective `dns=systemd-resolved` setting makes NetworkManager a producer of per-link DNS data. Compare `nmcli -f IP4.DNS,IP6.DNS device show "$ifname"` with `resolvectl status "$ifname"`; other producers can also supply link-specific settings.
2. **Which resolver does the application consult?** Inspect the `hosts:` line with `grep '^hosts:' /etc/nsswitch.conf`. An NSS lookup can go through `resolve`; a client that reads `/etc/resolv.conf` directly can take a different path. Check `ls -l /etc/resolv.conf` and its `nameserver` entries locally rather than replacing the file or assuming a stub address.
3. **Which process owns a local DNS/DHCP listener?** `ss -lunp` and `ss -ltnp` distinguish addresses, ports and transports; process metadata may require authorization. Correlate the identified PID with its unit/cgroup. A managed dnsmasq instance bound to one bridge can coexist with resolved on loopback. Its leases and generated configuration belong to that manager. Port 53 in use on one address does not mean port 53 is unavailable on all addresses.

## Where the catalog comes from

Utility pages correspond to public commands (and documented service helpers) in the selected networking families. Package directories may also contain private helpers, compiler/config scripts, libraries or several names for a single entry point. The folder indexes identify aliases and their behavior. Inventory can be reproduced locally:

```sh
pacman -Qo /usr/bin/nmcli /usr/bin/resolvectl /usr/bin/ss /usr/bin/firewall-offline-cmd
pacman -Ql iproute2 | awk '$2 ~ /^\/usr\/bin\/[^/]+$/ {print $2}'
readlink -f /usr/bin/nmtui-edit
man -w NetworkManager.conf
```

Use the package's help/man page for this installed build. In particular, a shared multicall binary may dispatch **different** functions based on its invocation name; follow its family index rather than substituting the `readlink` target in recipes.
