# unixcmd — query a known management socket

`unixcmd` sends a command to a local stream socket using a client-side parsing script. `-s` identifies the management socket; `-f` identifies that parsing script, **not** the daemon configuration. A command only has meaning to the protocol and daemon on that socket.

`pacman -Qo /usr/bin/unixcmd` and `man 1 unixcmd` identify this VDE2 utility. Check the socket owner, type and listening process before use. Choose the verified parsing script rather than assuming the defaults in the shared manual match the build. For a VDE switch use the [vdecmd invocation](vdecmd.md). A timeout or parser error is not evidence that a switch has no ports.
