# clockdiff — read ICMP timestamp-based clock offsets

`clockdiff` estimates the difference between the caller's and the destination's clocks from timestamp exchanges. It neither synchronizes clocks nor reports NTP state. `clockdiff -V` identifies the local build. If an ICMP timestamp test of the local stack itself is specifically useful and authorized:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/clockdiff --time-format iso 127.0.0.1
```

The loopback offset should be near zero within timestamp and scheduling resolution. A timeout can reflect unsupported or filtered ICMP timestamps even while regular echo works. `-o` and `-o1` instead use IPv4 timestamp options with echo; those have different compatibility constraints. The man page calls out `CAP_NET_RAW` and `CAP_SYS_NICE`. For a system clock discipline problem use the host time service's status; ICMP timestamps alone cannot establish synchronization quality. Source: `man clockdiff`.
