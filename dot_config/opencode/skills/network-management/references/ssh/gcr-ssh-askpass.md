# gcr-ssh-askpass — identify a GCR desktop credential prompt

`/usr/lib/gcr-ssh-askpass` (`gcr`) and `/usr/lib/gcr4-ssh-askpass` (`gcr-4`) provide graphical SSH askpass helpers. They serve the same role in different GCR generations. They are not the SSH signing agent or the desktop polkit agent.

Use `pacman -Qo /usr/lib/gcr-ssh-askpass /usr/lib/gcr4-ssh-askpass` to identify the packaged binaries without invoking a prompt. If agent-backed signing fails in a graphical session, check [gcr-ssh-agent](gcr-ssh-agent.md) and whether the initiating process has access to the intended display/session. Cancel an unexplained prompt; do not invoke an askpass helper standalone to capture its response. See [lxqt-openssh-askpass](lxqt-openssh-askpass.md) for OpenSSH's helper-selection environment.

Local reference: `ssh(1)` (`SSH_ASKPASS`); `gcr` and `gcr-4` package file lists.
