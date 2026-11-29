# gcr-ssh-agent — locate the desktop signing socket

The `gcr-4` package provides `/usr/lib/gcr-ssh-agent`, a wrapper for an OpenSSH signing agent. Its user socket unit specifies `%t/gcr/ssh` (`%t` is the user's runtime directory). `systemctl --user cat gcr-ssh-agent.socket` shows the installed setting; `systemctl --user status gcr-ssh-agent.socket gcr-ssh-agent.service` indicates whether it is available. The service may be inactive until a socket request arrives.

Compare the application's `SSH_AUTH_SOCK` with the intended socket, and use `ssh-add -l` in the relevant user session. The systemd user manager's environment and an already running shell can differ. If a terminal works while a desktop app reports no identities, establish which socket each uses before starting a competing agent.

Local reference: `/usr/lib/gcr-ssh-agent --help`, `gcr-ssh-agent.socket`, `gcr-ssh-agent.service`.
