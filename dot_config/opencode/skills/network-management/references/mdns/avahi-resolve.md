# avahi-resolve — forward and reverse lookups through Avahi

```sh
avahi-resolve -4 -n printer.local
avahi-resolve -6 -n printer.local
avahi-resolve -a 192.0.2.10
```

Use a known local peer/address in place of the examples. `-n` expects host names and `-a` addresses. The `avahi-resolve-host-name` and `avahi-resolve-address` symlinks select these modes. Separate families to catch a missing AAAA or A publication. A service *instance* (for example a printer display name) must first be resolved to its SRV target via [avahi-browse](avahi-browse.md).

A success is evidence from the Avahi daemon, not proof the name works in the application's namespace or its NSS configuration. Compare `getent ahosts printer.local` and, if resolved owns this path, `resolvectl --protocol=mdns query printer.local`. A reverse mapping need not match the forward label. Verify on the intended link; remote unicast DNS failure for `.local` is not corroboration of mDNS failure. See `man avahi-resolve`.
