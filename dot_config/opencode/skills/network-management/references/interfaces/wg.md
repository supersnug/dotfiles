# wg — check a running WireGuard tunnel

`wg show interfaces` lists WireGuard interfaces in the current network namespace. Select the tunnel's interface name for `$ifname`. `wg show "$ifname" listen-port` reads its local UDP port. For one expected peer, use its known public identifier as `$peer_public_key` and print only the measurements:

```sh
wg show "$ifname" latest-handshakes | awk -v peer="$peer_public_key" '$1 == peer {print "last_handshake_epoch=" $2}'
wg show "$ifname" transfer | awk -v peer="$peer_public_key" '$1 == peer {print "rx_bytes=" $2, "tx_bytes=" $3}'
```

On a successful query, no matching row means the peer was not listed; a matching timestamp of `0` means no completed handshake is recorded. A quiet peer can have an old timestamp. Compare byte counters before and after expected application traffic. If `wg` reports permission denied, the empty filtered output says nothing about the peer; authorize the exact `wg` read, leaving `awk` unprivileged.

For a recent handshake but an unreachable service, use `ip route get "$destination_ip"` for the **inner** destination. Confirm that its address falls within the intended peer's `AllowedIPs`; the kernel route chooses the interface and WireGuard then selects a peer by prefix. For addresses, DNS or persistent setup, identify [the tunnel owner](wg-quick.md). Avoid configuration dumps, `showconf` and secret fields: they can print private or preshared keys. `man wg`.
