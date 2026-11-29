# pppstats

`pppstats` reads kernel statistics on one PPP interface. Select the real interface from the [peer/PID check](pppd.md); the utility otherwise defaults to `ppp0`, which may belong to another connection.

```sh
pppstats -a -c 1 "$ifname"
pppstats -c 3 -w 2 "$ifname"
```

The first command reports cumulative receive/transmit bytes and packets. In the second, subsequent lines show changes over two-second intervals. `-w` without a count can run indefinitely. Increasing counters confirm traffic on that interface, not successful application requests or DNS resolution. An idle connected peer can have flat counters. If the interface disappeared or the kernel query fails, recheck its identity and compare `ip -s link show dev "$ifname"`. Local reference: `man 8 pppstats`.
