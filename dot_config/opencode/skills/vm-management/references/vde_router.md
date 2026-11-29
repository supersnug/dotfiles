# vde_router — inspect VDE router interfaces and routes

This is a Layer 3 router inside VDE. Its interface addresses, neighbor entries and routes belong to the router process; host `ip route` does not display them.

Identify it with `ps -C vde_router -o pid,ppid,user,comm` and correlate the management socket with `ss -xlpn` and the launcher's configuration. The installed binary's usage names `-c configfile` and `-M mgmt_socket`; the options prose in `man 1 vde_router` inconsistently labels the config switch `-r`. Inspect the existing launcher rather than trying flags on the live network.

On its verified management console (`vdeterm "$mgmt"`), begin with `help`, then standalone `ifconfig` and `route` to display current interfaces and the routing table. Compare the reported interface subnet and next hop to the intended VDE segment. Subcommands with arguments may modify state.
