# resolvectl — inspect systemd-resolved's view

**Establish the path.** Inspect locally; the results may contain VPN domains and private addresses. A running daemon does not establish that every application uses it.

```sh
systemctl is-active NetworkManager systemd-networkd systemd-resolved
readlink -f /etc/resolv.conf
grep -E '^(nameserver|domain|search)[[:space:]]' /etc/resolv.conf
grep '^hosts:' /etc/nsswitch.conf
```

- `/run/systemd/resolve/stub-resolv.conf` normally points clients at the local stub; `/run/systemd/resolve/resolv.conf` lists upstreams. Clients reading the latter can bypass resolved and lose split-DNS routing. A regular file, a different symlink, or an address of a local forwarder needs investigation; inspect content as well as the link. Resolved can also **consume** externally maintained `resolv.conf`.
- `resolve` in the NSS `hosts:` line lets libc use resolved directly, even when `dig` does something else. NSS order and bracketed return conditions matter. Compare [getent](getent.md).
- If NM manages the interface, check `nmcli device status`, then `nmcli -f GENERAL.CONNECTION,IP4.DNS,IP4.DOMAIN,IP6.DNS,IP6.DOMAIN device show "$iface"`; compare `NetworkManager --print-config` (`dns`, `rc-manager`) and the active connection profile. If networkd manages it instead, use `networkctl status "$iface"`. A manager can supply per-link data to resolved: the supplier and the answering resolver are different roles.

On this CachyOS installation `cachyos-settings` supplies `/usr/lib/NetworkManager/conf.d/dns.conf` with `dns=systemd-resolved`. Check the merged settings at runtime for overrides; this vendor setting alone establishes neither the `/etc/resolv.conf` layout nor which manager owns a given link.

**Explain the routing decision.** With resolved active:

```sh
resolvectl status
resolvectl dns "$iface"
resolvectl domain "$iface"
resolvectl default-route "$iface"
resolvectl query service.example.test.
resolvectl --cache=no --protocol=dns --type=A query service.example.test.
```

Compare global and per-link servers, `Current DNS Server`, search domains and route-only domains. `~example.test` selects that suffix without appending it to short names; `~.` matches everything unless a longer suffix wins. A search domain participates in routing **and** expands single labels. Equally specific links may be queried in parallel. Links marked DNS default route matter when no domain matches. The DNS default-route flag is distinct from the kernel's default IP route.

Compare the normal result to `resolvectl -i "$iface" --protocol=dns query service.example.test.` to test one link; that constraint changes the experiment. Inspect returned family, protocol, link (when shown), and authenticated status. Trusted local synthesis can be called authenticated; it is not proof of public DNSSEC. `--cache=no` bypasses resolved's cache for this query, not upstream caches. `resolvectl statistics` gives aggregate counters; it cannot identify which process made a lookup.

**Narrow the failure.** If `dig @"$server" service.example.test. A` works and resolved fails, check routing domains, the actual selected upstream, DNSSEC policy and resolver logs (`journalctl -b -u systemd-resolved -n 50 --no-pager`). If resolved succeeds but libc fails, check NSS and address family. If both succeed but the app fails, check its namespace, proxy or private DNS settings. Never send a private split-DNS name to a public server as a control.

`dns`, `domain`, and related commands with values **set** runtime state. `revert LINK` clears the link's settings, not just the last change; `flush-caches` affects other clients. For persistence make approved changes at the discovered configuration owner. Recheck per-link status and the original client after reconnection. `systemd-resolve` is a deprecated installed symlink: on this build even `systemd-resolve --help` prints just the migration notice and exits zero. Use `resolvectl query NAME`, `resolvectl status`, or `resolvectl statistics`; a successful exit from the legacy name is not evidence of a lookup. See `man resolvectl` and `man systemd-resolved`.
