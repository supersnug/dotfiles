# nm-dispatcher — diagnose NetworkManager event hooks

`/usr/lib/nm-dispatcher` is system activated. `systemctl cat NetworkManager-dispatcher.service` identifies its invocation; `journalctl -b -u NetworkManager-dispatcher.service` shows errors. Do not execute hooks manually as root to see what they do. Inspect the relevant file and event: scripts receive interface and action arguments, and events such as `dns-change` need not identify one interface.

NM reads hooks from `/usr/lib/NetworkManager/dispatcher.d/` and `/etc/NetworkManager/dispatcher.d/`; an administrative file of the same name takes precedence. Scripts must satisfy ownership, mode and executability requirements. `pre-up.d` hooks can delay activation even when an address has already appeared; a forced carrier loss is not guaranteed to emit `pre-down`. Match timestamps with `journalctl -b -u NetworkManager` and verify the intended result independently of hook exit. See `man NetworkManager-dispatcher`.
