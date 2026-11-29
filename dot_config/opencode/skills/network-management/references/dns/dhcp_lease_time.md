# dhcp_lease_time — ask local dnsmasq about one IPv4 lease

For a known address served by the **local** dnsmasq instance, `dhcp_lease_time 192.0.2.10` sends DHCPINFORM and prints the lease's remaining time. It is a query, not a renewal or a purely offline file read. Prefer the instance's lease database when an offline observation is needed.

An error or absent lease gives empty stdout, a diagnostic on stderr and a nonzero exit. Check stderr, the serving instance, and its current lease for that address before concluding the client has disconnected. Static addressing, DHCPv6 leases and leases from a router elsewhere are outside this helper's scope. See `man dhcp_lease_time`.
