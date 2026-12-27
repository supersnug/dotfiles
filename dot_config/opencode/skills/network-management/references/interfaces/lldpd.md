# lldpd — find the LLDP listener for a link

`lldpd.service` receives link-layer neighbor advertisements and, by default, also transmits local chassis and port information. Check which listener already has the information:

```sh
systemctl is-active lldpd.service
systemctl cat lldpd.service
nmcli device lldp list ifname "$ifname"
```

NetworkManager can receive LLDP independently when enabled on the profile. Its cache is separate from `lldpd`'s; if it answers the question, no other service is needed. For an active `lldpd`, use `lldpcli show interfaces ports "$ifname" details` to check the monitored port and [lldpcli](lldpcli.md) for received neighbors.

The unit and its overrides establish startup options (`-r` means receive only). `/etc/lldpd.conf` and `/etc/lldpd.d/*.conf` supply persistent daemon commands; `lldpcli show configuration` reports running settings. A socket error is different from a successful empty neighbor list. Check the unit and socket access instead of launching a second daemon. `man lldpd`, `man lldpcli`.
