# avahi-autoipd — diagnose IPv4 link-local fallback

```sh
avahi-autoipd --check "$iface"
ip -4 address show dev "$iface" scope link
ip -4 route show dev "$iface"
```

The check asks whether this daemon is running for the specified interface. A `169.254.0.0/16` address can also be supplied by NetworkManager or another client; confirm the owner before interpreting it as a DHCP failure. IPv4LL supplies on-link reachability, not an ordinary upstream gateway or lease.

Compare daemon messages for successful claim, conflict or removal with the active profile and the kernel state. The packaged [action hook](avahi-autoipd.action.md) applies address/route changes. Running the daemon with only an interface name starts allocation; `--refresh` is active signaling, not a status query. Avoid adding a second allocator when checking a manager-owned link. See `man avahi-autoipd`.
