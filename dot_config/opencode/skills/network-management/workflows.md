# Follow one failing connection

Use the actual destination, protocol, port, interface and namespace from the request. A successful test from the host is not a substitute for testing from the failing application. Work down only as far as the observations require.

## A host is reachable by address but not by name

1. Ask which fully qualified name should resolve, in which network context and by which resolver. Do not send internal names to a public resolver as a comparison. For a single-label name also identify the expected search domain.
2. Compare the three lookup paths:

   ```sh
   getent ahosts "$fqdn"
   resolvectl query "$fqdn"
   dig +time=2 +tries=1 @"$expected_resolver" "$fqdn" A
   ```

   Repeat for `AAAA` if IPv6 is involved. A direct `dig @server` skips the system's resolver selection; a successful direct answer alongside a failed resolved query points to resolver choice, per-link domains, transport or DNSSEC policy. A resolved answer alongside an application failure calls for checking NSS, application-specific DNS/proxy behavior, address family and namespace. `NXDOMAIN`, `SERVFAIL`, a timeout, and an empty answer to one record type are different results.
3. `resolvectl status "$ifname"` shows per-link DNS and routing domains. Compare with `nmcli -f IP4.DNS,IP6.DNS device show "$ifname"` and the **selected** connection profile. `~domain` is a DNS routing domain; it does not add a search suffix to short names. For `.local` service discovery also consider multicast DNS on the relevant link.
4. Correct the owning profile/service, then re-run the original application query. Flushing a cache cannot correct the wrong upstream or a missing routing domain.

## A service works locally but the intended client cannot connect

On the **service host**, choose `port` as a numeric TCP port:

```sh
ss -ltn "sport = :$port"
firewall-cmd --get-active-zones
firewall-cmd --get-zone-of-interface="$ifname"
```

- No listener: inspect the service unit and bind errors. A firewall exception cannot create a socket. A loopback-only listener is reachable only within that namespace. An IPv6 wildcard does not prove the service accepts IPv4.
- A listener exists: match the client's ingress interface and any source-based zone assignment. For the identified `zone`, compare `firewall-cmd --zone="$zone" --list-all` with `firewall-cmd --permanent --zone="$zone" --list-all`. Inspect referenced service definitions, rich rules and policies if needed; a missing literal port may be covered by a named service. For a forwarded container connection, trace forwarding and publication rather than assuming the host INPUT path.
- On the **intended client**, `ip route get "$server_ip"` checks route/source selection. Use a bounded application-specific connection to the intended endpoint. An HTTP status or SSH host-key exchange is evidence that a TCP session was established; troubleshoot the next protocol stage instead of opening another port.

If a new firewalld allowance is actually required, identify a specific authorized source/zone and service. Record whether that allowance already exists in runtime and permanent views. For a new bounded trial, use the online client's `--timeout` on the runtime rule, test from the intended client, then explicitly add the reviewed permanent rule and reconcile runtime. A timed runtime rule is not a permanent rule; avoid `--runtime-to-permanent` when other temporary exceptions may exist. Check both views after any reload.

## An Ethernet or Wi-Fi interface is “connected” but traffic goes the wrong way

```sh
nmcli -f DEVICE,TYPE,STATE,CONNECTION device status
ip -brief address show dev "$ifname"
ip rule show
ip route get "$destination_ip"
```

On a multi-homed host, compare the selected interface/source with what the application binds. If it binds a particular local IP, also try `ip route get "$destination_ip" from "$local_ip"`; inspect the matching routing table for that address family. A working default route does not override a more specific prefix or higher-priority policy rule. If both ends are on the same link, examine neighbor resolution before changing gateways. Check IPv6 separately, rather than disabling it to hide a policy mismatch.

For a persistent fix on an NM-managed link, inspect the matched profile's `ipv4.routes`, `ipv4.route-metric`, `ipv4.never-default` (or IPv6 equivalents). Test with a checkpoint or a separate recovery console as described in [nmcli](references/interfaces/nmcli.md); verify the original destination and a fresh management connection after the change.
