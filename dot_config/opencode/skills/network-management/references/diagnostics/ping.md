# ping — bounded ICMP echo for one address family

```sh
ping -4 -n -c 3 -w 5 127.0.0.1
ping -6 -n -c 3 -w 5 ::1
```

`-n` keeps names out of the output, `-c` bounds echo requests, `-w` sets an overall deadline in seconds. The examples distinguish the two local stacks. For a failing application, first compare its actual local bind address and address family; a working IPv4 loopback test says nothing about an IPv6-only bind.

Read the summary's transmitted/received counts and RTT min/avg/max/mdev (milliseconds). An explicit unreachable error differs from silence. Echo success does not verify a TCP listener; use [ss](../iproute/ss.md) next. A raw/ICMP socket permission error before the first request says nothing about packet loss. `ip route get` can still show the selected path without opening an ICMP socket.

`ping -M do -s 1472` specifies an IPv4 payload that, with ordinary 20-byte IPv4 and 8-byte ICMP headers, makes a 1500-byte IP packet with fragmentation prohibited. An error can diagnose a local MTU limit; successful loopback delivery cannot establish a physical path MTU. Reference: `man ping`, including exit status with combined count and deadline.
