# iwctl — use a standalone iwd station

After confirming [iwd owns the connection](iwd.md), use `iwctl station list` to find the station interface. `iwctl station "$ifname" show` reports its state. For a network survey, run `iwctl station "$ifname" scan`, then `iwctl station "$ifname" get-networks`; scan results arrive asynchronously.

To join, run `iwctl station "$ifname" connect "$ssid"` in the user's terminal so the client can prompt privately. Use the observed station and intended network name; do not put the passphrase on the command line. For an enterprise network, configure the organization's EAP credentials and server certificate policy first.

Verify with `iwctl station "$ifname" show`, then `ip -brief address show dev "$ifname"` and a route lookup for the intended destination. `iwctl known-networks list` lists remembered networks, not just visible ones. `iwctl station "$ifname" disconnect` drops the current link; `known-networks … forget` removes saved configuration and is unnecessary for a temporary disconnect. Avoid disconnecting the link that carries the current management session.
