# tracepath — distinguish hop observations from an MTU estimate

```sh
tracepath -4 -n -m 2 127.0.0.1
tracepath -6 -n -m 2 ::1
```

This iputils program uses UDP probes and the Linux error queue without requiring superuser privileges. `-n` avoids reverse lookup, `-m` caps the hop limit and `-l` chooses the initial packet length. Loopback examples illustrate the output without leaving the namespace.

`[LOCALHOST]` marks information from the local kernel. `pmtu N` is a path-MTU observation in bytes; `reached` marks the destination. `no reply` means the probe didn't yield a usable response; it does not identify a broken router. `asymm` estimates the return hop count and can be unreliable. If comparing a report to an application, verify the same address family, source policy and [selected route](../iproute/ip.md); a different transport or flow can take another path. `man tracepath`.
