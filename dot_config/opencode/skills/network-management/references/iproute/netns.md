# ip netns — locate the network namespace first

Interfaces, routes, neighbors and port bindings are per network namespace. Two processes can both listen on `127.0.0.1:8080` in different namespaces. The loopback in one cannot directly reach the other's loopback.

```sh
ip netns list
ip netns identify "$$"
readlink "/proc/$$/ns/net"
readlink "/proc/$pid/ns/net"
lsns -t net -o NS,TYPE,NPROCS,PID
```

Use the service's known local PID for `$pid`. Compare the `net:[inode]` identifiers for the two live processes. Equal identifiers mean the same stack. `ip netns` lists names under `/run/netns`; unnamed process/container namespaces can be absent. `lsns` only sees what the caller can inspect. A disappearing PID or unreadable `/proc` entry is not evidence of namespace equality.

For an existing name such as `blue`, `ip netns pids blue` lists visible processes whose primary network namespace matches it. If an authorized read needs namespace-entry privileges, limit desktop elevation to the command in question:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/ip -n blue -br address show
/usr/bin/pkexec --disable-internal-agent /usr/bin/ip -n blue -4 route show
/usr/bin/pkexec --disable-internal-agent /usr/bin/ss -N blue -lnt
```

For an **unnamed** namespace, confirm the PID still belongs to the intended service; enter only its network namespace for one read:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/nsenter --target "$pid" --net -- /usr/bin/ss -lnt
```

An empty listener table in the correct namespace calls for inspecting the service and its bind address. A listener in the other namespace explains why a host-local test missed it. Neither case requires moving an interface, attaching a name to a PID, or starting a privileged shell. References: `man ip-netns`, `man network_namespaces`, `man lsns`, `man nsenter`, `man ss`.
