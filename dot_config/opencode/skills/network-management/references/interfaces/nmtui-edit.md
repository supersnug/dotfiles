# nmtui-edit — edit the saved profile in a terminal

`nmtui-edit "$uuid"` enters the same editor as `nmtui edit "$uuid"`. Select the UUID from `nmcli -f NAME,UUID,TYPE,DEVICE connection show`; a profile name can be duplicated. Have the user enter any Wi-Fi secret in the terminal, not via the agent. If editing address settings, record the previous method, prefix, gateway, DNS and routes first. Editing a profile that happens to be inactive is a different operation from moving traffic to it.

After saving, inspect `nmcli -f connection,ipv4,ipv6 connection show uuid "$uuid"`. To apply it, plan for activation separately; do not assume that **OK** changed the kernel's current route. See [nmcli](nmcli.md) for checkpointed activation and rollback, and `man nmtui` for this installed entry point.
