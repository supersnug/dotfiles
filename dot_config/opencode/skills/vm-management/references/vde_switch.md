# vde_switch — inspect guest switch ports

The switch learns and forwards Ethernet frames between VDE ports. It may run as an ordinary user, entirely in userspace, or attach to a host TAP. `-sock` selects the data communication directory; `-M` selects a separate management socket. An optional `-f` rc file supplies startup commands; live settings may have changed since. Historical manuals give differing default socket paths, so match the actual instance.

```sh
ps -C vde_switch -o user,pid,ppid,comm
ss -xlpn
```

Match the Unix socket path, owning user and PID where visible. Check the known launcher's unit or user service for its socket and rc paths. `stat -- "$mgmt"` confirms type and filesystem permissions, not that a daemon is answering. For a verified accessible management socket use `vdeterm "$mgmt"` then `help`, `port/print` and `logout`. `port/print` lists endpoint attachments; correlate their port numbers and VLAN information with the expected local clients. `bridge link show` describes only the kernel bridge side, if one exists. See `man 1 vde_switch`.
