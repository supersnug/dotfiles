# avahi-autoipd.action — inspect address and route callbacks

```sh
pacman -Qo /etc/avahi/avahi-autoipd.action
less /etc/avahi/avahi-autoipd.action
ip -4 address show dev "$iface" scope link
ip -4 route show dev "$iface"
```

This executable is called by `avahi-autoipd` with an event, interface and IPv4LL address. On `BIND`, the packaged Linux `ip` branch manages the `:avahi` label and adds a link-scoped high-metric default route. On `CONFLICT`, `UNBIND` or `STOP`, it removes related state. Inspect the actual hook since a local administrator can replace it.

A working link-local address does not imply this route is preferred for ordinary unicast traffic. Check `ip route get "$destination_ip"` for the actual selection. Compare a natural daemon event with the resulting state; do not manually replay the hook, which can flush labeled addresses and change routes. See `man avahi-autoipd.action`.
