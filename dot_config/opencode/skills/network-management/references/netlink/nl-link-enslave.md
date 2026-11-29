# nl-link-enslave

Attaches an existing member interface to a master using libnl's bonding API. With **no arguments** it prints the positional syntax and exits before opening a socket:

```sh
nl-link-enslave
```

The order is **master first, member second**. Before an authorized attachment inspect both names with `ip -details link show dev "$master"` and `ip -details link show dev "$member"`. Verify the member is available, the bond is the intended one, and the management path does not depend on the old configuration. Afterward `ip link show master "$master"` should include the member; check bond status as well, since membership alone does not establish carrier.
