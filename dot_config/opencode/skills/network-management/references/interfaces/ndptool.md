# ndptool — observe IPv6 discovery on a link

`libndp` installs `/usr/bin/ndptool`. Start with `ip -6 address show dev "$ifname"`, `ip -6 route show dev "$ifname"` and `ip -6 neigh show dev "$ifname"` to decide what is missing. If a host has only a link-local address or no default route, a **router advertisement** is a different thing to check from a neighbor cache entry.

On the intended local link, use `ndptool -i "$ifname" -t ra monitor` for a bounded observation of router advertisements; it may need raw-socket privileges. Stop after the relevant interval. No output in a short window does not prove there is no router. Compare the advertised lifetime/flags with the running routes and the profile's IPv6 method. For a single adjacency problem, `ns` and `na` select solicitation and advertisement messages instead. `man ndptool` documents message types; monitoring does not change addresses or announce a router.
