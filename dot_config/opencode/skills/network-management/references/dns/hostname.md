# hostname — kernel name versus resolved name

```sh
hostname
hostname --short
hostname --fqdn
getent hosts "$(hostname)"
```

The no-argument form reads this UTS namespace's hostname. Inetutils obtains the fully qualified form through name resolution: a short kernel name can map to an FQDN in `/etc/hosts`, or fail to resolve. Compare the canonical result, not merely whether the two strings differ. `--ip-addresses` looks up the host name; use `ip address` to inventory interfaces instead.

A positional name or `--file` requests a change. For persistence and transient-versus-static diagnosis use [hostnamectl](hostnamectl.md); neither tool publishes an authoritative DNS record. See `man hostname`.
