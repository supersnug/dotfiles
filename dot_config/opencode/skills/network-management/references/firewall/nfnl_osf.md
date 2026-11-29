# nfnl_osf — identify the OS signature loader

This utility populates or removes kernel OS-fingerprint signatures for an existing xtables `osf` match. It is not a status reader. For a local configuration audit, `pacman -Ql iptables` identifies the packaged database `/usr/share/xtables/pf.os`; inspect unit or configuration references to that file and the policy using the match. The file's presence alone does not indicate a database was loaded.

`-f` selects the signature file and `-d` requests removal instead of addition; both operations are state-changing. Do not run them to diagnose a missing file. The installed manual distinguishes argument, file-format and netlink errors; a nonzero result from a loader is not evidence about a remote system. Keep access decisions grounded in authenticated identity rather than inferred OS labels.

Local references: `man nfnl_osf`, `man iptables-extensions` (osf), `/usr/share/xtables/pf.os`.
