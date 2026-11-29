# avahi-browse — locate one type of service

```sh
avahi-browse --resolve --terminate _ipp._tcp
avahi-browse -c -p -k _ipp._tcp
```

The first collects a bounded browse and resolves instances to target hostname, port, address and TXT when available. The second inspects what is in the cache, using semicolon-separated fields, escaped names and raw service types. Treat TXT fields as peer-supplied data. `+` means an instance appeared, `=` that it resolved, `-` that it disappeared. A `+` alone does not provide an endpoint.

Compare interface and protocol, since the same instance may appear through IPv4, IPv6 or several interfaces. Use `-l` to exclude this machine's advertisements if checking for a remote one. A finite browse is not proof of absence; cache-only mode can miss a newly started peer. Test a known advertisement from its own link, then check the actual service listener.

`avahi-browse-domains -t` selects `avahi-browse -D -t` to discover browsing **domains**, not all devices. `--dump-db` only lists the local type-description database. See `man avahi-browse`.
