# systemd-resolved — distinguish service, stub listener and upstream failures

`systemd` supplies `/usr/lib/systemd/systemd-resolved`; systemd manages its lifecycle. Use [resolvectl](resolvectl.md) for live queries. Inspect the unit and the merged configuration separately:

```sh
systemctl status systemd-resolved.service
systemd-analyze cat-config systemd/resolved.conf
ss -lnut 'sport = :53'
resolvectl status "$ifname"
```

A running service can answer NSS clients over its local API even when an application expecting the DNS stub cannot use port 53. Conversely, a reply on port 53 may come from a different local resolver. Match the listener's address and process, then check whether the application uses NSS, reads `/etc/resolv.conf`, or sets its own DNS servers. The merged config is **global policy**; it does not enumerate dynamic per-link DNS sent by NetworkManager.

For a failing link, compare its routing domains, current server and DNSSEC result in `resolvectl` with `journalctl -b -u systemd-resolved --since "$start"`. A validation failure, a missing route to the upstream, and a local bind conflict call for different fixes. For a persistent per-profile change, edit the appropriate NetworkManager profile and verify the resulting link settings before touching `resolved.conf`. Test the original client's lookup after the change. See `man 8 systemd-resolved` and `man 5 resolved.conf`.
