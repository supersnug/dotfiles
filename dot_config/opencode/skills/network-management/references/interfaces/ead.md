# ead — identify wired Ethernet authentication

The iwd package ships `/usr/lib/iwd/ead` and `ead.service` for **wired** Ethernet authentication. Use `systemctl is-active ead.service` and `systemctl cat ead.service` to identify the service without starting it. For an existing deployment compare `journalctl -b -u ead.service --since "$start"` with the wired port's carrier state and the intended 802.1X policy.

Carrier alone does not prove authentication, and successful authentication does not assign an IP address. If NetworkManager owns wired 802.1X on this port, inspect its profile rather than starting a second authenticator. See `man ead`.
