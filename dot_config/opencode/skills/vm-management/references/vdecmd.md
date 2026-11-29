# vdecmd — send a VDE management command

`readlink /usr/bin/vdecmd` resolves to `unixcmd`, but the invocation name matters for defaults. This package ships `/etc/vde2/vdecmd`, the client protocol script that sends a command, parses the reply and logs out. It does not describe the switch topology.

For a **known switch management** socket, `vdecmd -s "$mgmt" -f /etc/vde2/vdecmd port/print` requests the live endpoint table. Compare the returned port and endpoint to the intended guest or helper. A refusal, missing parser, or protocol mismatch is different from an empty table; verify the socket in [vde_switch](vde_switch.md). A data socket is not interchangeable with the management socket. Local manual: `man 1 vdecmd` (shared with `unixcmd`).
