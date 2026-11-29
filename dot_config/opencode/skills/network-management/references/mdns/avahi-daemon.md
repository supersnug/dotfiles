# avahi-daemon — identify the multicast responder

```sh
systemctl is-active avahi-daemon.service avahi-daemon.socket
avahi-daemon --check
journalctl -b -u avahi-daemon.service -n 40 --no-pager
ss -lun 'sport = :5353'
```

`--check` uses exit status to report an already running daemon; it does not browse for peers. A port 5353 listener alone does not identify Avahi or guarantee multicast reaches a particular link. Check `/etc/avahi/avahi-daemon.conf` for interface allow/deny policy, IPv4/IPv6 enablement, published host names and reflection; use separate observations on both links when troubleshooting routed networks. Do not enable reflection merely to test a missing service.

`/etc/avahi/hosts` maps static host addresses and `/etc/avahi/services/*.service` defines static service advertisements. Match service type and port to the real listener. Verify with `avahi-browse -rt _ipp._tcp` for a printer or the relevant service type, ideally from the affected link. The journal can show interface joins, host-name collisions and service registration errors.

The daemon's reload mechanism rereads static service definitions and applicable resolver-derived DNS-server announcements, **not** `avahi-daemon.conf`. Any approved daemon-level reconfiguration should account for interrupted publications and verify them again. See `man avahi-daemon`, `man avahi-daemon.conf`, `man avahi.service`.
