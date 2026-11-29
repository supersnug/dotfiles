# sshd — validate the server policy for one connection

1. On the server, identify the actual service and config with `systemctl cat sshd.service`. Check its `ExecStart` for `-f` or `-o`. Included files are read where `Include` occurs; later text does not necessarily override an earlier value.
2. Validate the same config and model the client **as the server sees it**. Use the actual server-side service privilege when host keys require it; do not copy private host keys out or loosen permissions.

   ```sh
   /usr/bin/sshd -t -f /etc/ssh/sshd_config
   /usr/bin/sshd -T -f /etc/ssh/sshd_config \
     -C user=admin,host=workstation.example.net,addr=192.0.2.15,laddr=192.0.2.40,lport=22
   ```

   A silent zero status from `-t` means syntax and key sanity checks passed. `-T -C` prints effective directives including matching `Match` blocks. Neither starts a listener. `host` denotes the connecting host, `laddr` the server. For unprivileged **parse-only** review, `sshd -G -f /etc/ssh/sshd_config` can print the configuration without `-T`'s additional host-key checks. Use `-T`, not `-G`, when supplying `-C`.
3. Compare `pubkeyauthentication`, `authenticationmethods`, `authorizedkeysfile`, user/group allow/deny rules, `permitrootlogin`, `forcecommand`, `chrootdirectory` and `subsystem` with the intended account. A key accepted as the first of multiple required methods is not a completed login. With `StrictModes`, check ownership/writability of the home, `.ssh` directory and authorized-keys file. Also check per-key restrictions.
4. Correlate a single attempt with `journalctl -u sshd.service --since '10 minutes ago'` (or the actual service instance). `ss -ltn` checks the listening address/port independently. A config test reads files on disk: it cannot prove which config the running process loaded or that traffic reaches it.

For an approved policy change, preserve a working admin session and a recoverable copy of the affected files. Validate first, reload the actual service, then verify a **new independent login** with the intended policy before closing the existing session. If that fails, restore the previous files, revalidate and reload from the working session.

Local reference: `sshd(8)`, `sshd_config(5)`.
