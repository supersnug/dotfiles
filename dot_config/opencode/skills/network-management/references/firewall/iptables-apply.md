# iptables-apply — timed IPv4 update with confirmation

This script saves current IPv4 rules, restores the candidate, then asks whether **new** connections work. A negative response or confirmation timeout makes it attempt to restore the saved rules. Here it calls unsuffixed `iptables-save` and `iptables-restore`, so it covers their nft compatibility view only. It does not protect native tables, legacy rules, IPv6, routes, connection state or unrelated file edits.

1. Keep independent console access, verify sole ownership and test the complete candidate with `iptables-restore --test CANDIDATE`. Check that this operation cannot create unrelated tables absent from the old snapshot.
2. Use an interactive terminal for the exact approved command, e.g. `iptables-apply -t 60 CANDIDATE`. The packaged default timeout is 10 seconds. Omitting the file selects `/etc/iptables/iptables.rules`; an explicit trusted path avoids ambiguity.
3. While the prompt is pending, verify a *new* connection independently over the intended path. Confirm only after it succeeds. Without `-w` the successful trial does not write the boot file. `-w SAVEFILE` separately authorizes overwriting a file with the successful save output.
4. After a timeout, disconnection or script error, inspect the current rules before any retry. Rollback relies on the script remaining able to execute restore and on its save file covering the affected state. An interrupted process is not a durable timer.

Local sources: `/usr/bin/iptables-apply`, `man iptables-apply`. The script has a compatibility hook for an executable `/etc/init.d/fail2ban`; check for it before assuming no other service is touched.
