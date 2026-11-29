# lsns — identify the process's network namespace

`lsns` (`util-linux`) lists namespaces visible through the current `/proc` and mount view. To check why a local service and your shell see different interfaces, identify the service's current PID from its owner, e.g. `systemctl show "$unit" -p MainPID --value`. Use a positive, live PID for the intended service, not the first process in a global list.

```sh
lsns -t net -p "$pid" -o NS,TYPE,NPROCS,PID,USER
readlink "/proc/$pid/ns/net"
readlink /proc/self/ns/net
```

`NS` is the namespace inode number, corresponding to `net:[number]` from `readlink`. Equal numbers while both processes are live mean a shared network namespace; processes in different containers can share one. `PID` in the summary is a representative (lowest visible PID), and `USER` describes that process, not the service that configured the network.

For an authorized host overview, omit `-p "$pid"` but keep the explicit columns to avoid printing full arguments. Permissions, PID visibility and namespaces held without a visible member limit this inventory. Conversely, `ip netns list` lists named handles; it need not list an unnamed service namespace. If the process exited or access is denied, report that limitation. Sources: `man 8 lsns`, `lsns --list-columns`.
