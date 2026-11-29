# vde_cryptcab — identify a legacy VDE transport

This legacy VDE2 utility transports VDE frames between compatible cable endpoints using its own encrypted datagram protocol. It is not a Linux bridge or a generic VPN management client.

Use `pacman -Qo /usr/bin/vde_cryptcab` to identify the installed binary and `ps -C vde_cryptcab -o pid,ppid,user,comm` for existing processes. Correlate the identified process's service and local switch attachment; a local port is not evidence of successful remote connectivity. Record the package/version (`pacman -Q vde2`) and component name for compatibility review, without reading keys, dumping traffic or starting the transport. Local inventory source: `man 1 vde_cryptcab`.
