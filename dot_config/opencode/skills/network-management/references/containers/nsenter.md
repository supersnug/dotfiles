# nsenter — inspect a process's network namespace

Use `nsenter` (`util-linux`) to answer a question **inside an existing, authorized local network namespace**. Its interfaces, routes and listeners can differ from those on the host. First prefer the service's own read-only inspection interface (e.g. [Docker network inspection](docker.md)).

Resolve `$pid` from the intended service or container manager; use [lsns](lsns.md) to compare its network namespace inode with the caller's. If the PID was replaced or the owner/inode no longer matches, resolve again. For a stable named namespace handle, verify its provenance and inode (`stat -Lc '%i' "$handle"`) against the selected namespace.

```sh
nsenter --target "$pid" --net -- /usr/bin/ip -brief address show
```

For the verified handle the equivalent selector is `--net="$handle"` instead of `--target "$pid" --net`. Enter only the network namespace and name the exact read-only program; no interactive shell, environment import or other namespace selection is necessary. Compare the address output to the intended interface/subnet. Repeat the PID/namespace check if the service restarted during observation.

Network-namespace entry may require privilege even for an `ip` display command. Use the root skill's desktop authorization for that exact diagnostic, or report denial. Because the mount namespace stays unchanged, a resolver query that reads `/etc/resolv.conf` this way is not necessarily using the service's resolver file. Reference: `man 1 nsenter`.
