# vdetap and libvdetap.so — identify an emulated TAP

`vde2` includes `/usr/lib/vde2/vdetap` (private executable) and `/usr/lib/vde2/libvdetap.so` (TAP emulation library). `vdetaplib` is the **manual name**, not a user command. This compatibility layer lets legacy TAP consumers use a VDE switch instead of a real kernel TAP.

```sh
pacman -Qo /usr/lib/vde2/vdetap /usr/lib/vde2/libvdetap.so
ps -C vdetap -o pid,ppid,user,comm
```

For an existing consumer, identify its launcher's use of the library and the configured switch from its definition, then compare the switch endpoint table. Absence from `ip tuntap show` is expected for an emulated device. The helper is intended for its library, not standalone startup; do not dump a process environment to determine ownership. Local reference: `man 1 vdetaplib`.
