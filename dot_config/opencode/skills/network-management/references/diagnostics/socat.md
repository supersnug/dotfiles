# socat / socat1 — distinguish address-open errors from transfer errors

`socat` links to `socat1` here. It opens its two addresses in order, then transfers bytes between them. Address type determines whether a name refers to a stream, a listener, a datagram or a file descriptor.

```sh
socat -V
socat -hh
printf '%s\n' 'loopback diagnostic' | socat -u STDIN STDOUT
```

The last example demonstrates EOF and one-way transfer with **no** network connection. For a known local service supposed to accept a connection on port 5432:

```sh
socat -d -d -T 2 STDIO TCP4-CONNECT:127.0.0.1:5432,connect-timeout=2 </dev/null
```

`connect-timeout` bounds the connect phase; `-T` is an inactivity timeout in the transfer phase. Inspect the diagnostics on stderr: failure opening the second address precedes any payload delivery. A connect followed by EOF here is expected since stdin is `/dev/null`. This does not validate the application's wire protocol. For a Unix-domain service use [ss -lx](../iproute/ss.md) to distinguish pathname from abstract addresses before choosing `UNIX-CONNECT` or `ABSTRACT-CONNECT`. See `man socat`, particularly *ADDRESS TYPES* and *DIAGNOSTICS*.
