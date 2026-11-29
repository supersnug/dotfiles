# avahi-dnsconfd.action — trace how a discovered resolver is applied

```sh
less /etc/avahi/avahi-dnsconfd.action
command -v resolvconf
readlink -f /etc/resolv.conf
```

Events carry add/remove (`+`/`-`), address, interface index and protocol, plus environment lists for the interface and all interfaces. The shipped script selects among available helpers; its `resolvconf` branch uses an interface-qualified `.avahi` name. If no helper is available its fallback can replace `/etc/resolv.conf` directly. Do not invoke it manually as a test.

Check the **actual** branch and provider: a systemd [resolvconf](../dns/resolvconf.md) compatibility link does not implement every openresolv convention. Use daemon logs for rejected interface names or registration failures, and `resolvectl status "$iface"` when applicable to see whether settings reached the intended interface. Compare an actual application lookup with that result: a non-stub resolver file can bypass the per-link list. See `man avahi-dnsconfd.action`.
