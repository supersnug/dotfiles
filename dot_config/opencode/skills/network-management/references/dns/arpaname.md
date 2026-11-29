# arpaname — derive a reverse DNS owner offline

```sh
arpaname 192.0.2.10 2001:db8::10
```

The IPv4 output is `10.2.0.192.IN-ADDR.ARPA` (no final dot printed). Append the final dot when using the absolute owner in a zone file. IPv6 expands and reverses **nibbles**, not colon-separated groups, under `IP6.ARPA.`. Use this to check an owner in a candidate reverse zone without performing DNS traffic.

To verify publication, query `dig @"$server" -x 192.0.2.10`. A syntactically correct reverse name does not create its PTR or prove you manage its delegation; classless IPv4 delegations can introduce CNAMEs. See `man arpaname`.
