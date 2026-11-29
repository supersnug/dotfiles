# host — quick forward or reverse record check

```sh
host -W 2 -R 1 -t MX example.test. "$server"
host -t A service.example.test. "$server"
host 192.0.2.10 "$server"
```

The server is the final argument without `@`. A numeric subject selects a reverse lookup; a PTR name is independent of its forward address. Check the returned host's A/AAAA records separately if you need forward-confirmed reverse DNS.

Select the RR type to avoid interpreting the default multi-type summary as an address-only test. `-4`/`-6` choose the transport family, not the record type. `host -v` gives response detail; switch to [dig](dig.md) for flags and authority data. This is DNS, not `/etc/hosts` lookup despite the command's name. See `man host`.
