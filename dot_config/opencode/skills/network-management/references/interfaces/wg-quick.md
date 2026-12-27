# wg-quick — identify who set up a WireGuard interface

`wg-quick` is a setup script, not a monitoring daemon. With `$ifname` set to the tunnel interface, compare the systemd instance, NetworkManager's active profiles and what the kernel actually selected:

```sh
systemctl show "wg-quick@${ifname}.service" -p LoadState -p ActiveState -p SubState
nmcli -f NAME,UUID,TYPE,DEVICE connection show --active
ip -brief address show dev "$ifname"
ip route get "$destination_ip"
```

The packaged instance normally reads `/etc/wireguard/IFNAME.conf`; `active (exited)` is expected after successful one-shot setup. An inactive instance does not rule out manual setup. NetworkManager can also display an externally created interface: confirm whether a saved profile owns activation before editing it. Use [wg](wg.md) for current peer measurements regardless of the owner.

By default `wg-quick` derives routes from `AllowedIPs`; a default prefix can install policy routing, so also check `ip rule show` (or `ip -6 rule show` for IPv6). A custom `Table` or hooks can change that behavior. `up` and `down` can run hooks and alter DNS and routes; `SaveConfig=true` can overwrite file edits at shutdown. Do not cycle the tunnel to inspect it or print the configuration with `strip`, which retains key material. `man wg-quick`.
