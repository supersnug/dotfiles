# idiag-socket-details

Inspect local IPv4 kernel socket diagnostics when investigating a TCP listener or queued data. Start with one line per socket:

```sh
idiag-socket-details --summary
```

Use `--details` for a multiline dump or `--stats` for the statistics supplied by the kernel. Match the **local** endpoint and state; an established connection with the port at the peer end is different from a local listener. Cross-check listeners with `ss -4 -ltn`; check `ss -6 -ltn` separately for IPv6. This version requests `AF_INET`, so absence here cannot rule out an IPv6 listener.
