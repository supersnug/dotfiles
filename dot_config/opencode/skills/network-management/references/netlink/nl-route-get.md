# nl-route-get

Ask which route the local kernel would use for one IPv4 destination, without probing that destination:

```sh
nl-route-get 127.0.0.1
```

Check the route type (loopback commonly yields a local route), output interface and selected source where shown. Compare with `ip route get 127.0.0.1`. This build parses the destination as IPv4; use `ip -6 route get ::1` for the IPv6 loopback equivalent. If the application binds a source or uses a routing mark, a destination-only lookup may make a different decision. Use `ip route get` with the actual selectors for that case.
