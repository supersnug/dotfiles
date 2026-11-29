# getent — test the application's libc path

```sh
grep '^hosts:' /etc/nsswitch.conf
getent ahosts service.example.test
getent ahostsv4 service.example.test
getent -s files hosts service.example.test
```

`ahosts` uses `getaddrinfo` and reports socket types; STREAM/DGRAM/RAW lines for one address do not mean three DNS answers. `hosts` uses the older host lookup interfaces and may return a different family. `-s files` isolates the local files backend for comparison; it does not change NSS configuration. For a reverse lookup, supply an address to `getent hosts`.

An entry from files, local hostname synthesis or mDNS can succeed with no unicast DNS record. Compare the same name and family with [dig](dig.md) and [resolvectl](resolvectl.md). Exit 2 for a keyed lookup means a key wasn't found through the selected path; it is not a DNS response code. Browsers, containers and static binaries may use a different path. See `man getent`, `man nsswitch.conf`.
