# netcap — inspect capabilities of local socket owners

```sh
netcap --advanced --list-interfaces
netcap --advanced --interface lo --no-color
```

From **libcap-ng**, this tool ties local binds to processes and their capabilities/defenses. In advanced mode the report is grouped by interface, protocol and bind. A wildcard listener can be projected onto multiple interfaces: repeated rows need not be distinct sockets. Firewall policy and application authentication still affect access.

Classic `netcap` selects processes with capabilities that are using certain socket families, so absence from that report is not evidence that a port is unused. Unprivileged callers may see incomplete ownership and protocol coverage. For one socket cross-check [ss](../iproute/ss.md); for the scope and permission limits see `man netcap`.
