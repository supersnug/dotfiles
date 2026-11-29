# dig — compare DNS answers without losing the failure evidence

Select an approved resolver for the name in question. `-r` ignores `~/.digrc` for reproducible output; the trailing dot fixes the exact query name.

```sh
dig -r service.example.test. A
dig -r @"$server" service.example.test. AAAA +time=2 +tries=1
dig -r @"$server" service.example.test. AAAA +tcp +time=2 +tries=1
dig -r @"$authority" example.test. SOA +norecurse
```

Read `SERVER`, question, `status`, flags, answer and authority. `NOERROR` with no requested type and an SOA in authority often means NODATA; check for aliases or a referral. `NXDOMAIN` means the queried name (possibly a CNAME target) does not exist from this server's perspective. `SERVFAIL` indicates processing failure, possibly validation; `REFUSED` often reflects policy. A timeout has **no** DNS response code. Exit status alone cannot distinguish a useful answer from NXDOMAIN.

A direct authoritative SOA should have `aa`; compare serials at the zone's own servers for replication problems. `rd` is the client's recursion request, `ra` the server's advertised capability. UDP truncation (`tc`) normally causes a TCP retry; if UDP and TCP differ, inspect transport policy before changing records. `+short` hides status and authority and is a poor first diagnostic. `+dnssec` requests DNSSEC records, not local validation; use [delv](../dnssec/delv.md). Default `dig` reads `resolv.conf`, not NSS; `+trace` sends iterative queries outside the normal path and is inappropriate for private split zones. See `man dig`.
