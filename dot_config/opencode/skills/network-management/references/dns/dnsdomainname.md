# dnsdomainname — derive the canonical name's suffix

```sh
dnsdomainname
hostname --fqdn
getent hosts "$(hostname)"
```

Inetutils resolves the kernel hostname with `getaddrinfo`, takes the canonical name, and prints the part after the first dot. A blank suffix or lookup error calls for checking the local host entry and NSS order. It does not establish that the machine is joined to a directory domain or that the suffix is used for search.

Compare `resolvectl domain` or the actual client's `search` settings for single-label expansion. If only the local canonical name is wrong, changing all search domains would address a different problem. See `man dnsdomainname`.
