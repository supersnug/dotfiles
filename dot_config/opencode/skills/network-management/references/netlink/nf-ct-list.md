# nf-ct-list

Read a snapshot of the namespace's connection-tracking table. For example, narrow an authorized inspection to IPv4 TCP entries whose original destination is loopback:

```sh
nf-ct-list --family=inet --proto=tcp --orig-dst=127.0.0.1 --format=details
```

Distinguish original and reply tuples, especially when addresses are translated. A conntrack timeout is time remaining in kernel state, not application uptime. A successful empty result means no matching tracked entry at the instant of the dump; a permission or cache-allocation error means no snapshot was obtained. For listening sockets consult `ss -ltn` instead.
