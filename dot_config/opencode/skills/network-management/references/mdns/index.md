# mDNS and DNS-SD on the local link

A `.local` hostname lookup and a DNS-SD service browse answer different questions. A service instance's PTR leads to SRV/TXT data; the SRV target still needs an address, and the application still needs to listen at the advertised port. mDNS normally stays on one link (UDP 5353); guest isolation, VLANs and multicast policy can explain why one peer sees an advertisement and another does not.

| Task | Reference |
|---|---|
| Inspect Avahi daemon/configuration and local publications | [avahi-daemon](avahi-daemon.md) |
| Discover/resolve service instances or browsing domains | [avahi-browse](avahi-browse.md); `avahi-browse-domains` = `avahi-browse -D` |
| Map a host name/address | [avahi-resolve](avahi-resolve.md); `avahi-resolve-host-name` = `-n`, `avahi-resolve-address` = `-a` |
| Register a temporary service or address | [avahi-publish](avahi-publish.md); `avahi-publish-service` = `-s`, `avahi-publish-address` = `-a` |
| Change the running daemon's advertised name | [avahi-set-host-name](avahi-set-host-name.md) |
| Inspect IPv4 link-local fallback and its address/route callback | [avahi-autoipd](avahi-autoipd.md), [avahi-autoipd.action](avahi-autoipd.action.md) |
| Inspect discovery of unicast DNS servers and its resolver callback | [avahi-dnsconfd](avahi-dnsconfd.md), [avahi-dnsconfd.action](avahi-dnsconfd.action.md) |

Compare Avahi with [getent](../dns/getent.md) (libc NSS order) and [resolvectl](../dns/resolvectl.md) (resolved's own per-link mDNS policy). An Avahi tool resolving a name does not mean every application uses Avahi; a `dig` query to a unicast nameserver is not an mDNS test. Browse only the service type relevant to the task; TXT data and device names can be private.
