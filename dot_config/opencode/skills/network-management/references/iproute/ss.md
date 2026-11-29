# ss — find a local listener and read socket queues

```sh
ss -lnt
ss -lnu
ss -ltnp 'sport = :5432'
ss -lxnp
ss -s
```

`-l` selects listeners (including unconnected UDP endpoints), `-n` keeps numeric ports, `-t/-u/-x` select TCP/UDP/Unix sockets. A TCP service bound to `127.0.0.1` or `[::1]` is loopback-only; `0.0.0.0` means all local IPv4 addresses. An IPv6 wildcard alone does not tell you whether IPv4-mapped connections are accepted. Check the service's socket settings. A Unix socket path, including an abstract name printed with `@`, has no TCP port.

If a known port is absent, check the family and [namespace](netns.md) before drawing conclusions. `-p` can omit process information for sockets the user cannot inspect. For one approved ownership lookup: `/usr/bin/pkexec --disable-internal-agent /usr/bin/ss -ltnp 'sport = :5432'`. Multiple owners can reflect socket activation, inheritance or multiple listeners.

```sh
ss -tn state established '( sport = :5432 or dport = :5432 )'
ss -tinm state established 'sport = :5432'
ss -nto state syn-sent
ss -nt state close-wait
```

For an **established TCP** socket, sustained `Recv-Q` growth means bytes waiting for the local reader; sustained `Send-Q` growth means outgoing bytes have not yet been acknowledged. Take two samples during the symptom. In `-i` output, compare RTT, retransmissions and congestion window for the *same* local/peer tuple. `-m` shows socket memory accounting; buffer limits are not queued payload sizes. A single nonzero queue is ordinary during transfer.

For a **TCP listener**, `Recv-Q` is pending connections waiting for accept and `Send-Q` is the configured backlog limit. If the queue repeatedly fills, check application accept latency and `nstat -asz 'TcpExtListen*'`. Many `CLOSE-WAIT` sockets persisting in one process suggest it has yet to close its side after peer EOF. `SYN-SENT` alone does not identify a firewall: consult the [selected route and neighbor](ip.md). Local reference: `man ss`, especially *STATE-FILTER* and *EXPRESSION*.
