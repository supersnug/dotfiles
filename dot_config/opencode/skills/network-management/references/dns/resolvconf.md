# resolvconf — identify the compatibility provider

```sh
command -v resolvconf
pacman -Qo /usr/bin/resolvconf
readlink -f /usr/bin/resolvconf
readlink -f /etc/resolv.conf
```

Here `systemd-resolvconf` installs a link to `resolvectl`. Invocation as `resolvconf` selects a limited input interface, not openresolv's database of snippets. For the read-only equivalent of “what DNS is in effect?”, use `resolvectl status` when resolved is running. `resolvconf -l` is unsupported by this provider.

A DHCP/VPN hook calling `resolvconf -a LINK` supplies `nameserver` and `domain`/`search` lines on standard input; the provider registers them **with resolved** for that interface. `-d LINK` unregisters link settings. `-x` approximates exclusivity with `~.`; a more specific routing domain can still win. `-m` does not implement metric ordering. `-f` can hide a missing interface, so a successful hook alone is insufficient.

Trace the hook's interface argument and compare it with `resolvectl status "$iface"` after the normal connection event; then test the real client. The compatibility command need not rewrite `/etc/resolv.conf`, and a client using an upstream list directly may never see the assigned split DNS. See [resolver path checks](resolvectl.md) and the compatibility section of `man resolvectl`.
