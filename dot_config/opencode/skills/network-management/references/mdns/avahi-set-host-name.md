# avahi-set-host-name — temporary advertised hostname

For a collision report, first read `journalctl -b -u avahi-daemon.service -n 40 --no-pager` and identify the name actually selected. Compare a resolution of the current `.local` name with the local interface address; a different device may already own the proposed name.

For an approved temporary rename, use a single host label, for example:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/avahi-set-host-name example-node
```

Check the daemon log for collision handling; verify `avahi-resolve -n example-node.local` from the affected link and re-browse a service that refers to this host. This affects the running daemon only. On restart, Avahi uses its configuration/system hostname again. A persistent system rename belongs to a different owner; see [hostnamectl](../dns/hostnamectl.md). See `man avahi-set-host-name`.
