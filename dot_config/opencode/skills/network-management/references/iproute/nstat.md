# nstat — compare protocol counters without disturbing the baseline

```sh
nstat -asz 'TcpRetransSegs' 'TcpExtListen*'
nstat -asz 'Udp*Errors' 'Ip6InDiscards'
```

`-a` uses absolute totals, `-s` preserves the tool's history, `-z` includes counters whose value is zero. Quote wildcard names so the shell does not expand them. Take the same sample before and after a symptom in the same network namespace. Kernel versions expose different counters; an absent name is different from a returned zero.

Growing `TcpRetransSegs` counts retransmissions across TCP connections, not the cause or a particular peer. Narrow with `ss -ti`. Rising `TcpExtListenOverflows` alongside a full accept queue points towards an application falling behind. For UDP, compare receive-buffer errors to socket memory and application read rate; don't add a subcounter to a total if it is already included. `man nstat`.
