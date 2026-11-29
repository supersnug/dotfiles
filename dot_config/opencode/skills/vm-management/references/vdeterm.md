# vdeterm — query a VDE management socket

`vdeterm` is an interactive terminal for a VDE **management stream socket**, with editing and history. It is the installed console client even where older VDE manuals suggest `unixterm`. It does not take a switch data directory, host interface, or network address.

Resolve the owner's management path via its service definition and `ss -xlpn`, then check `stat -- "$mgmt"`. With read access approved by the owner, `vdeterm "$mgmt"` opens a control session. Use `help` and select only the daemon's display commands (e.g. `port/print` for `vde_switch`); use the session's logout command to leave. Check the prompt and returned data before attributing a result to the switch: routers and filters have different control languages. See `man 1 vdeterm`.
