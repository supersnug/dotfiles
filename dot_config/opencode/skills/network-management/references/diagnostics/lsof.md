# lsof — match a process and an open socket

```sh
lsof -nP -iTCP:5432 -sTCP:LISTEN
lsof -nP -a -p "$pid" -i
lsof -nP -a -p "$pid" -U
```

`-nP` keeps hosts and ports numeric. In the first query the TCP state distinguishes listeners from clients. In the PID queries **`-a` intersects selections**: without it, independent selectors can show files belonging to other processes. The last query selects Unix-domain sockets, including those without a filesystem pathname. Use a known service PID.

Read `FD` and `NAME` together: one process may hold multiple descriptors or inherited sockets. A missing owner can mean restricted `/proc` visibility; check the kernel-side listener via [ss](../iproute/ss.md). If a single port ownership query requires desktop authorization, use `/usr/bin/pkexec --disable-internal-agent /usr/bin/lsof -nP -iTCP:5432 -sTCP:LISTEN`. `man lsof`.
