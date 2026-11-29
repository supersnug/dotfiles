# avahi-dnsconfd — discovery of unicast DNS servers via Avahi

```sh
systemctl is-active avahi-daemon.service avahi-dnsconfd.service
avahi-dnsconfd --check
journalctl -b -u avahi-dnsconfd.service -n 40 --no-pager
```

This optional daemon subscribes to advertised **unicast DNS servers** and invokes a local action script as servers appear/disappear. It is not required for ordinary `.local` hostname or service browsing. Compare advertised-server events with the resolver owner and current per-link DNS data; a running process alone does not mean its hook was accepted.

If only service discovery fails, use [avahi-browse](avahi-browse.md). If unicast resolver settings unexpectedly change, inspect the [action hook](avahi-dnsconfd.action.md) before considering daemon changes. Starting or refreshing the daemon can affect unicast DNS; use `--check` for a non-mutating running-state test. See `man avahi-dnsconfd`.
