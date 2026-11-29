# dhcp_release6 — inspect a DHCPv6 release before retirement

`dhcp_release6 --help` lists the required fields. Unlike DHCPv4, identify the binding by the client DUID, server DUID, **decimal IAID**, assigned IPv6 address and receiving interface. Confirm it is a managed DHCPv6 lease; an SLAAC address has no matching lease to release.

For an approved preflight, the installed `--dry-run` mode formats the packet and exits without sending. The documented root invocation on this desktop is:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/dhcp_release6 --dry-run \
  --iface "$iface" --client-id "$client_duid" --server-id "$server_duid" \
  --iaid "$iaid" --ip "$lease_ipv6"
```

Packet bytes include client/server identifiers; inspect locally. Successful formatting does not confirm server acceptance or that the client has relinquished the address. Omitting `--dry-run` changes the operation to a real release. After separately approved retirement, verify the exact IAID/address binding in the server's lease data, not merely whether the client still has other IPv6 addresses. See `man dhcp_release6`.
