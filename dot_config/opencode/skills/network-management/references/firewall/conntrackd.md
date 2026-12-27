# conntrackd — inspect an existing state replication service

`conntrackd` is an optional userspace daemon for firewall state replication or statistics collection. For a configured instance, check the service first, then query its control socket:

```sh
systemctl is-active conntrackd.service
conntrackd -s
conntrackd -s network
```

`-s` reports daemon statistics; use `-s network` on a synchronization node to inspect its replication traffic. Compare two readings while relevant flows are active. Replication counters describe exchanges between firewalls; they do not demonstrate that a client connection succeeded. To inspect the local kernel's own flow table or counters, use [conntrack](conntrack.md), even when the daemon is inactive.

The packaged configuration is `/etc/conntrackd.conf`. For a nondefault instance, identify its configured path and control socket from its service definition; query with the matching `-C` path. An unreachable socket is not evidence of an empty kernel table. Cache commits, flushes and forced resynchronization change state and are not status checks. `man conntrackd`, `man conntrackd.conf`.
