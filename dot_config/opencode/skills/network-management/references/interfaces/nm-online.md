# nm-online — interpret NetworkManager readiness

`nm-online -q -t 10` waits up to ten seconds for NetworkManager to report connected. Exit 0 means its readiness condition is met, 1 means offline/timeout, 2 means another error. `nm-online -s -q -t 10` instead waits for NetworkManager's **startup processing to finish**. These conditions do not guarantee a DNS answer or that a given remote application is reachable.

For a boot delay inspect `systemctl cat NetworkManager-wait-online.service`, `systemd-analyze critical-chain network-online.target` and `journalctl -b -u NetworkManager -u NetworkManager-wait-online`. Look for a profile waiting on unavailable hardware, carrier or an address. Check dependencies before changing boot behavior; reducing a timeout can mask an unready network-dependent mount. `man nm-online`.
