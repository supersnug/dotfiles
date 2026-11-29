# pppd

`pppd` negotiates the point-to-point link and network protocols. For PPPoE, the installed `pppoe.so` plugin attaches to an Ethernet or VLAN device (`nic-INTERFACE`); the negotiated PPP interface carries the IP traffic. The plugin's presence proves neither a session nor use of a particular NIC.

1. Run `ps -C pppd -o pid,ppid,user,comm` and `systemctl list-units --all 'ppp@*.service'`. For a known instance, `systemctl show "$unit" -p MainPID -p ControlGroup -p FragmentPath -p DropInPaths -p ActiveState`; inspect `/proc/$pid/cgroup` for a verified PID. A manager-launched daemon should be managed through that manager.
2. The packaged `ppp@.service` invokes `pppd call %I`: the instance selects `/etc/ppp/peers/PEER`. Other inputs are `/etc/ppp/options`, the invoking user's `~/.ppprc`, device-specific `/etc/ppp/options.ttyname`, then command-line options and included files (`call`, `file`). The package also ships IP up/down scripts and hook directories; they can affect DNS or addresses after negotiation. Consult `man 8 pppd` for option scope and privilege rules.
3. If present, compare the PID in `/run/pppN.pid` with the process above; with `linkname`, `/run/ppp-NAME.pid` identifies the logical link. Recheck that the PID is current. Use `ip -br addr show dev "$ifname"` and `ip route show dev "$ifname"` (also `ip -6 route show dev "$ifname"` for IPv6). Device existence or a running daemon alone does not establish successful IP negotiation; the default route can legitimately belong elsewhere.

For a NetworkManager connection use `nmcli -f NAME,TYPE,DEVICE connection show --active` to match the profile and device. Trace changes to the owning profile or service rather than invoking a second daemon on the same lower link.
