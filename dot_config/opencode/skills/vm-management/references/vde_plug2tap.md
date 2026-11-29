# vde_plug2tap — match a VDE port to a host TAP

This helper joins a VDE switch port and a host Ethernet TAP in both directions. Two objects are involved: the selected VDE socket/port and the TAP netdevice. A TAP may exist before attachment or remain after detachment.

Use `ps -C vde_plug2tap -o pid,ppid,user,comm` and identify the TAP name and VDE socket from the owning service. Inspect `ip tuntap show`, `ip -d link show dev "$tap"` and `bridge link show dev "$tap"` for the kernel side. Compare VDE `port/print` on the matching switch with `ip -s link show dev "$tap"` for endpoint presence and existing traffic. Neither TAP persistence nor an empty kernel bridge membership implies a VDE port is attached. `man 1 vde_plug2tap` describes its options; starting the program creates an attachment.
