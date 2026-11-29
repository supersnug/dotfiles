# nc / nc.openbsd / netcat — test one known local TCP listener

All three names select the installed OpenBSD netcat binary. Confirm the service is supposed to be listening at the example port before connecting:

```sh
ss -lnt 'sport = :5432'
nc -4 -nvz -w 2 127.0.0.1 5432
```

`-z` performs the TCP connection check without sending application data, `-w` bounds connection wait, `-v` reports the result and `-n` avoids name resolution. A success means the local TCP handshake completed, not that the server accepted a query or authentication. Refusal usually means no matching listener or an explicit reject; compare family, bind address and [namespace](../iproute/netns.md). Timeout is not sufficient to identify a filtering rule.

For a service intentionally bound to IPv6 loopback, the corresponding single endpoint is `nc -6 -nvz -w 2 ::1 5432`. UDP has no equivalent handshake: `nc -uz` success does not prove a service replied. Use `ss -lnu` and the application's own diagnostics instead. Source: `man 1 nc`.
