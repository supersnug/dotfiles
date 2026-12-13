# virtproxyd — trace a client through the libvirt RPC proxy

A client using the compatibility Unix socket or a configured remote TLS listener may reach `virtproxyd` first. The proxy forwards requests to the responsible modular daemon, such as `virtqemud` for domains or `virtstoraged` for pools. A direct local driver connection can therefore work even when the proxy path fails.

```sh
systemctl list-sockets --all 'virtproxyd*.socket'
systemctl cat virtproxyd-tls.socket
journalctl -b -u virtproxyd.service --since "$start"
```

Check which address the client actually uses. With socket activation, the socket unit owns the listener; an inactive service before the first connection is normal. For a failure before TLS authentication, compare the listener, certificate and trust configuration. For an error after the RPC reaches its driver, check that daemon's socket and journal. Do not start a TCP listener to test an existing Unix or TLS connection. See `man virtproxyd`.
