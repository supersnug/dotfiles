# ipcalc — check IPv4 subnet boundaries offline

```sh
ipcalc -n -b 192.0.2.70/26
ipcalc -n -b 192.0.2.0/24 255.255.255.192
```

The first address belongs to `192.0.2.64/26`: the ordinary host range is `.65` through `.126`, and `.127` is the broadcast address. The second command divides the `/24` into four `/26` networks beginning at `.0`, `.64`, `.128` and `.192`. Compare these boundaries when reviewing a proposed profile or route; a calculated host address is not evidence that the address is available or assigned.

Arch's `ipcalc` package is the Jodies IPv4 calculator. `-n` suppresses color and `-b` hides binary output. It does not inspect interfaces or send probes. For an actual route decision, use `ip route get "$destination_ip"`. `man ipcalc`.
