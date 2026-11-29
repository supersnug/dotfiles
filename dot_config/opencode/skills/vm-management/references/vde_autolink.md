# vde_autolink — identify automatically maintained switch connections

`vde_autolink` supervises VDE links. An endpoint reappearing after a client exits may have a supervisor rather than a persistent switch port.

`ps -C vde_autolink -o pid,ppid,user,comm` identifies running instances. See the existing launch definition for its rc file: `man 1 vde_autolink` documents system `/etc/vde_autolink.rc`, user `~/.vde_autolinkrc` and a `-f` override. Distinguish the switch data path, the switch management socket and the supervisor's own management socket when correlating ownership. Match child PIDs and the switch port table; the presence of an rc file does not prove any connection is active. Avoid collecting complete connection definitions.
