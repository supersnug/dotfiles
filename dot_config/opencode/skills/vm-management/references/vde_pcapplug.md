# vde_pcapplug — identify a VDE attachment to a host interface

This libpcap-based connector joins a host interface to a VDE switch and forwards in both directions. It is an active connector, not a passive interface listing command. Distinguish it from the TAP-based `vde_plug2tap`.

For inventory, use `pacman -Qo /usr/bin/vde_pcapplug` and `ps -C vde_pcapplug -o pid,ppid,user,comm`. Correlate the interface and socket from the existing launch definition with `ip -d link show dev "$ifname"` and the owning switch's port table. A physical interface need not appear as a Linux bridge slave for this kind of attachment. See `man 1 vde_pcapplug` for the package's description; no capture or test attachment is needed to identify it.
