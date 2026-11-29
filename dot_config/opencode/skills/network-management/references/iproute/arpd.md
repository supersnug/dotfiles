# arpd — identify a userspace ARP cache

Most hosts use only the kernel neighbor table. `arpd` is an optional IPv4 daemon that collects gratuitous ARP information in a disk database and can serve kernel requests. Running it without options starts a daemon; it is not the command to inspect the current ARP cache.

Use `ip -4 neigh show` for current kernel mappings and `arpd -h` for this build's options. On a system already using the daemon, its administrator can inspect a **copy of an existing** database with `arpd -l -b /path/to/arpd-copy.db`. The columns are interface index, IPv4 address and MAC or `FAILED` with a timestamp. Map an index to a link with `ip -o link show`. A stored negative entry or old MAC need not match the current link. `man arpd` describes database paths and the optional kernel-helper settings.
