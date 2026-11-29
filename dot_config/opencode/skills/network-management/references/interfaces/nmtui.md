# nmtui — use a human-operated NetworkManager terminal

Use this in a real terminal for an interactive profile or a password that must stay out of agent input. The package creates three symlinks into the same program:

| Invocation | Equivalent screen | Consequence |
|---|---|---|
| `nmtui-edit "$uuid"` | `nmtui edit "$uuid"` | Edit the saved profile; saving alone need not reconfigure a running device |
| `nmtui-connect` | `nmtui connect` | Select and activate/deactivate a connection; can interrupt the route to this machine |
| `nmtui-hostname` | `nmtui hostname` | Set the system hostname; not the SSID, profile name or a DNS record |

Find the intended UUID in `nmcli connection show` first. Keep another working connection for risky activation. The edit screen can reveal a Wi-Fi password or sharing QR code; neither belongs in a screenshot or auth handoff. Verify afterward with `nmcli connection show --active`, `nmcli device show "$ifname"` or `hostnamectl --static`, according to the screen used. See `man nmtui`.
