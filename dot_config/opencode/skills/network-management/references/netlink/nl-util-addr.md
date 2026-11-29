# nl-util-addr

Parse an address with libnl and resolve it to a host string using the system resolver. A local example:

```sh
nl-util-addr 127.0.0.1
```

Compare with `getent hosts 127.0.0.1`. The spelling depends on name-service configuration (including `/etc/hosts`); a printed name is not evidence of a DNS query or of connectivity. For nonlocal addresses the resolver may consult external name services. This utility neither assigns the address to a link nor tests whether a service is running there.
