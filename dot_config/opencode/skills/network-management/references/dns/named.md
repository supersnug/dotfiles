# named — identify the active BIND instance and its role

```sh
named -V
systemctl show named.service -p ActiveState -p ExecStart -p FragmentPath -p DropInPaths
journalctl -b -u named.service -n 50 --no-pager
ss -lnut 'sport = :53'
```

`named -V` reports build options without starting a server. A bare `named` starts one. The packaged unit uses `/usr/bin/named -f -u named`; look for runtime overrides (`-c` alternate config, `-t` chroot). `ss` identifies listeners but an unprivileged view may not identify the owning process. Multiple services can bind different addresses on port 53.

1. Use [named-checkconf](named-checkconf.md) on the correct config and [named-checkzone](named-checkzone.md) on the intended primary zone. Resolve relative file paths against `options { directory ...; };`, respecting views and chroot.
2. For an authoritative zone, ask the intended listener directly: `dig @"$authority" example.test. SOA +norecurse`. Check `aa`, owner and serial; then check the affected RR and each intended secondary. A functioning recursive cache is not proof the zone loaded.
3. For recursion, use a known name allowed by the resolver's ACLs from the affected client context. Check `ra` and status, upstream reachability and validation errors. `REFUSED` can be a correct policy result. Compare view-specific data from the right source network.

Use [rndc](rndc.md) for authenticated control-state queries if already authorized. Dynamic zones can be newer than the base file because of journals; inline signing can maintain distinct signed and unsigned versions. Do not start another instance against the same working or key directory to diagnose a failed load. See `man named`, `man named.conf`.
