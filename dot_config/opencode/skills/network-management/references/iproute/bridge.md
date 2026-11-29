# bridge — trace Linux bridge forwarding

Find the bridge master first. Replace `br0` and `enp1s0` with the actual master and member port.

```sh
ip -d link show type bridge
ip -br link show master br0
bridge -d link show master br0
bridge vlan show dev enp1s0
bridge vlan show dev br0
bridge fdb show br br0
bridge mdb show dev br0
```

1. **Can the port forward?** `master br0` confirms membership; `forwarding` permits ordinary traffic. STP learning/blocking is distinct from physical carrier. Inspect `learning`, `flood`, `isolated`, or `locked` if the port is up but traffic behaves differently from other ports.
2. **Is the VLAN admitted?** First check `vlan_filtering` in the bridge's detailed link output. With filtering enabled, both ends of the forwarding path need membership in the intended VID. `PVID` classifies untagged ingress; `Egress Untagged` affects transmission. Bridge `self` membership matters for traffic destined to the host via the bridge.
3. **Where was the source MAC learned?** `bridge fdb show br br0 brport enp1s0` narrows to a port; append `vlan 20` to test a specific VID. Dynamic entries can age out. Local/permanent entries do not establish that a remote station sent a frame. If the route uses a gateway, compare its MAC in `ip neigh` to the FDB's port/VLAN. They answer different questions.
4. **Only multicast affected?** The MDB tracks group forwarding membership rather than unicast MAC learning. Compare group and port with the intended receiver; an empty MDB alone is not proof of a dropped packet.

`bridge monitor fdb` watches later MAC-learning changes (Ctrl-C to stop). Repeated moves of one MAC between unexpected ports during ordinary traffic justify checking the topology. For drops after the egress decision, inspect [tc counters](tc.md). Source: `man bridge`, `man ip-link`.
