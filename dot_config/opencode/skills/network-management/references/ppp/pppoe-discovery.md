# pppoe-discovery

`pppoe-discovery` tests the **discovery** stage of PPP over Ethernet. It sends a PADI broadcast and reports concentrators replying with PADO. It does not authenticate, create a PPP session, or test IP routing.

Start offline with `pppoe-discovery -V`, `man 8 pppoe-discovery` and `pacman -Ql ppp | grep '/pppoe\.so$'`. Identify the lower device from the owning PPPoE profile, then use `ip -d link show dev "$lower"` to check link state and VLAN parent/tag, if applicable. Do not infer the access circuit from the default route; do not use the negotiated `pppN` interface as the Ethernet device.

`pppoe-discovery -I "$lower"` is an **active raw-Ethernet probe**, only for an explicitly authorized access circuit. No offer may reflect carrier, VLAN, service selection or upstream availability. An offer confirms two-way discovery on that circuit only; verify an existing session through [pppd](pppd.md). Do not use packet dump options for this check.
