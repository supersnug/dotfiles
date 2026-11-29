# DNS: follow the lookup that failed

Determine the lookup path before changing DNS. A libc application, a VPN with per-link DNS, a browser using its own resolver, and `dig` can return different answers on a healthy system. In the examples, replace `example.test.`, documentation addresses, and shell variables with the **intended** name, resolver, and interface. Keep private names on their intended resolver.

| Question | Tool |
|---|---|
| Who supplies DNS, and which link handles this suffix? | [resolvectl](resolvectl.md); deprecated `systemd-resolve` entry point |
| Which daemon, unit configuration and local listener serve those lookups? | [systemd-resolved](systemd-resolved.md) |
| What does the installed `resolvconf` interface actually update? | [resolvconf](resolvconf.md), systemd compatibility mode |
| What addresses does libc return? | [getent](getent.md) |
| Which name does the machine use? | [hostname](hostname.md), [hostnamectl](hostnamectl.md), [dnsdomainname](dnsdomainname.md) |
| What did this particular DNS server say? | [dig](dig.md) for the packet, [host](host.md) for a quick RR lookup, [nslookup](nslookup.md) for an interactive comparison |
| Does a c-ares client see the same data? | [adig](adig.md) for raw DNS questions, [ahost](ahost.md) for address/name lookup |
| Compare a small group of questions at one server | [mdig](mdig.md), pipelined queries |
| Construct a reverse owner name without a lookup | [arpaname](arpaname.md) |
| Which BIND instance and zone are loaded? | [named](named.md), [rndc](rndc.md) |
| Is this configuration or record loadable? | [named-checkconf](named-checkconf.md), [named-checkzone](named-checkzone.md), [named-rrchecker](named-rrchecker.md) |
| Convert zone data, inspect updates or runtime zone declarations | [named-compilezone](named-compilezone.md), [named-journalprint](named-journalprint.md), [named-nzd2nzf](named-nzd2nzf.md) |
| Prepare a dynamic update and its scoped credentials | [nsupdate](nsupdate.md), [ddns-confgen](ddns-confgen.md), [tsig-keygen](tsig-keygen.md) |
| Prepare control-channel credentials | [rndc-confgen](rndc-confgen.md) |
| Inspect a caching forwarder or local DHCP server | [dnsmasq](dnsmasq.md), [dhcp_lease_time](dhcp_lease_time.md), [dhcp_release](dhcp_release.md) (v4), [dhcp_release6](dhcp_release6.md) (v6) |

`named-checkzone`/`named-compilezone` and `ddns-confgen`/`tsig-keygen` are hard-linked in this BIND package. Their defaults, outputs, and uses differ. For chain validation and signing see [DNSSEC](../dnssec/index.md); for link-local names and service discovery see [mDNS](../mdns/index.md).
