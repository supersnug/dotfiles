# chat

`chat` is a `ppp` package helper invoked by some `pppd` connection scripts. It exchanges expected and outgoing strings; the script can be passed as arguments or with `-f`. It is not a PPP session monitor, and ordinary Ethernet PPPoE discovery does not require it.

Identify it with `pacman -Qo /usr/bin/chat` and `man 8 chat`. During an existing connection attempt, `ps -C chat -o pid,ppid,comm` can tie a short-lived helper to its launcher without printing the conversation or arguments. Resolve the parent to the named peer's `connect` script through the owner. A script timeout or abort occurs before normal PPP negotiation; a successful exchange alone does not verify a PPP address. Do not replay the exchange or enable echo/verbose logging to identify the link.
