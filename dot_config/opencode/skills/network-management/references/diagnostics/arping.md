# arping — interpret an IPv4 link-layer reachability test

An ARP request asks which MAC owns an IPv4 address on one broadcast domain; it does not traverse an IP router. With a routed destination it is the **next hop** on the egress link that needs a MAC. Loopback cannot exercise Ethernet ARP.

```sh
arping -V
ip -4 route get 192.0.2.50
ip -4 neigh show dev enp1s0
```

These inspect the program and local state without generating an ARP broadcast. For an existing `arping` diagnostic, check its `-I` interface, `-c` count, `-w` deadline and mode. In ordinary request mode a response names the sender MAC. In `-D` duplicate-address detection **silence** is success (exit 0); in `-U`/`-A` announcement modes replies are not expected and the command can change neighbors' caches.

A failed resolution in [ip neigh](../iproute/ip.md) on a bridge member warrants checking [bridge port/VLAN membership](../iproute/bridge.md). No raw-socket permission means no ARP test was performed. Use IPv6 neighbor discovery rather than `arping` for IPv6. Source: iputils `man arping`.
