# nmtui-connect — select an activation in a local terminal

`nmtui-connect` opens the activate/deactivate screen (`nmtui connect`). This changes live connectivity. Compare `nmcli connection show --active` with `nmcli device status` before selecting an entry. Prefer an existing, verified profile UUID rather than creating a second profile for an already configured network.

If secrets are needed, enter them in the local TUI or the desktop secret agent. After activation verify which UUID is active on which device, then check the chosen address, route and target application. For a remote session that depends on the interface, use [nmcli's checkpoint flow](nmcli.md) from a terminal with a recovery path rather than deactivating the current profile in this screen.
