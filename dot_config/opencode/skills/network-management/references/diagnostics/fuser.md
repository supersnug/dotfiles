# fuser — identify the process using a known local port

```sh
fuser -v -4 -n tcp 5432
fuser -v -6 -n udp 5353
```

Here `-n` selects the naming space (`tcp` or `udp`), not numeric output or a Linux network namespace. `-4` and `-6` select address family. Verbose output adds user and command; by design PIDs are printed to stdout and descriptive fields to stderr. No result can reflect access limits, namespace scope or a closed socket. `fuser` can match a connected socket with that local port as well as a listener; check the state with [ss](../iproute/ss.md).

For a bind conflict, identify the owner before deciding what to do; `-k` sends a signal and is not needed for diagnosis. See psmisc's `man fuser`.
