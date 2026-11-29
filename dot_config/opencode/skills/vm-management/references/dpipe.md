# dpipe — identify a VDE process pipe

`dpipe` launches processes and connects their file descriptors in both directions. It is a VDE2 package utility, not an Ethernet switch, and has no per-link configuration file, IP address or management socket. Its participants are selected by the launcher.

Use `pacman -Qo /usr/bin/dpipe` and `man 1 dpipe` for inventory; the program has no documented help flag. To identify an existing chain, inspect the owning service's process tree using PID, parent PID and command **name**. Match the participant that actually attaches to VDE with the switch port table. A pipe alone establishes neither a reachable peer nor a kernel bridge.
