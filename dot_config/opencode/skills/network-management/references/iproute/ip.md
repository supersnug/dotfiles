# ip — follow a local forwarding decision

`ip` reads live kernel state in the caller's network namespace. Start in the [application's namespace](netns.md). The examples use documentation addresses: substitute the actual destination/source of a known connection. `route get` asks the kernel for its decision without sending a probe.

## Find the link and usable source address

```sh
ip -br link show
ip -br address show
ip -details link show dev enp1s0
ip -4 address show dev enp1s0
ip -6 address show dev enp1s0
ip -s link show dev enp1s0
```

`UP` inside angle brackets means administratively enabled; `LOWER_UP` reports lower-layer carrier. An Ethernet interface with `UP` and `NO-CARRIER` points to the link before routing. `state UNKNOWN` is normal for some virtual links, including loopback. `master` identifies an upper device such as a bridge; that device may own the IP address. An IPv6 `tentative` address is undergoing duplicate-address detection, `dadfailed` indicates failure, and `deprecated` affects source selection. A `scope link` address alone does not provide global IPv6 connectivity. Compare RX/TX error and discard counters across the incident, not just since boot.

## Explain a route choice

```sh
ip -4 route get 192.0.2.55
ip -4 rule show
ip -4 route show table main
ip -4 route show table all
ip -6 rule show
ip -6 route show default
```

Read the result as *destination → `via` next hop (if any) → `dev` egress → `src` chosen source*. `local … dev lo` means delivery here, even if the destination address was assigned to another device. No `via` usually means an on-link destination. For a gateway route, resolve the **gateway**, not the final destination, in the neighbor table.

Rules run in increasing priority number. A lookup in a table with no usable match can fall through to a later rule. Within the chosen table, compare prefix lengths before metrics. A low default-route metric cannot override a matching more-specific route. `unreachable`, `prohibit` and `blackhole` are deliberate route types: adding another default is not a diagnosis.

Match the failing application's selectors if policy routing is involved:

```sh
ip -4 route get 192.0.2.55 from 192.0.2.10 ipproto tcp dport 5432
ip -4 route get 192.0.2.55 uid 1000
ip -4 route get fibmatch 192.0.2.55
ip -4 route show table 100
ip nexthop show
```

Use an actual assigned source and rule-referenced table. `fibmatch` asks for the matched forwarding-table entry rather than just the resolved path. If a route has `nhid`, inspect the referenced nexthop/group. For marked or VRF-bound sockets, include the known `mark` or `vrf` in the lookup. A successful lookup establishes neither a live gateway nor a listening service.

## Separate address resolution from transport

```sh
ip -4 neigh show dev enp1s0
ip -6 neigh show dev enp1s0
ip neigh show to 192.0.2.1 dev enp1s0
ip -ts monitor link address route neigh dev enp1s0
```

`REACHABLE` means recently confirmed. `STALE` means a usable cached mapping awaits confirmation; it is common while idle. `DELAY` and `PROBE` can be normal during revalidation. `INCOMPLETE` means resolution is pending; recurring `FAILED` for the selected next hop during normal use points to wrong subnet, carrier, VLAN or peer availability. Check [bridge VLAN membership and FDB](bridge.md) for a bridged port. Empty output can mean nothing has recently needed resolution; loopback and point-to-point links need no Ethernet ARP. Avoid clearing a neighbor cache to test this.

The monitor waits for future changes; stop with Ctrl-C. Pair it with an initial snapshot. If route and neighbor agree, check the service bind and queues with [ss](ss.md). For structured output use `ip -j address show` or `ip -j route show table all`. Local references: `man ip`, `man ip-link`, `man ip-address`, `man ip-route`, `man ip-rule`, `man ip-neighbour`, `man ip-monitor`.

## Add and remove a temporary address deliberately

If the link belongs to NetworkManager and the user wants a lasting setting, [edit the owning profile](../interfaces/nmcli.md). For a temporary **additional IPv4 address** on an explicitly selected test link, set `cidr` to an assigned, unused address/prefix. Confirm the namespace, existing addresses, subnet routes and whether the proposed prefix would change routing for the current session. An address not listed locally might still be in use by another host.

```sh
ip -4 address show dev "$ifname"
ip -4 route show dev "$ifname"
# After review, if the address is not already present:
/usr/bin/pkexec --disable-internal-agent /usr/bin/ip -4 address add "$cidr" dev "$ifname"
ip -4 address show dev "$ifname"
ip -4 route show dev "$ifname"
```

The kernel may add a connected prefix route as well as a local route. Verify the source chosen for the intended destination with `ip -4 route get "$dest_ip"`. To undo **the address just added**, run `/usr/bin/pkexec --disable-internal-agent /usr/bin/ip -4 address del "$cidr" dev "$ifname"` and compare both views with the baseline. Do not use `address flush`, `route flush`, or `replace` to resolve a collision: those affect pre-existing state.
