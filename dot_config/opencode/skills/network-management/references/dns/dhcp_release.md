# dhcp_release — retire a local dnsmasq IPv4 lease

This server-side helper tells the local DHCP server to release an exact lease. It is not the way to renew the workstation's own address. Start with `man dhcp_release` and, for the affected local lease, `dhcp_lease_time "$lease_ipv4"`; check the correct instance's lease store.

Before an approved retirement, confirm the client has stopped using the address; removing server bookkeeping does not remove an address from a running client. Match the receiving interface, IPv4 address, hardware address and, if present, lease client identifier. The client identifier is optional; quoted `'*'` means missing. Values must come from the same lease, not guesses based on a hostname.

The helper requires root and has no dry-run mode; use the root skill's privilege instructions. Verify the lease has disappeared from the correct server and check for an immediate reacquisition before considering reuse. For DHCPv6 see [dhcp_release6](dhcp_release6.md).
