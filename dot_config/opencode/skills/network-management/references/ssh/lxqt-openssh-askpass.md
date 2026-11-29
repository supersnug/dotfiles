# lxqt-openssh-askpass — identify the desktop prompt

`/usr/bin/lxqt-openssh-askpass` is a graphical helper for OpenSSH. `/usr/lib/ssh/ssh-askpass` can point to it. It returns the user's response to its caller; running it directly in a shell, pipe or recorder is not an appropriate diagnostic.

Check `command -v lxqt-openssh-askpass` and `readlink -f /usr/lib/ssh/ssh-askpass` without opening a dialog. The calling process's TTY, display session, `SSH_ASKPASS` and `SSH_ASKPASS_REQUIRE` determine whether a dialog is requested. A service or batch job can lack a display even when a desktop login works.

For an unexpected dialog, cancel it and identify the initiating client. For unattended SSH intended to use an already authorized identity, `-o BatchMode=yes` prevents interactive confirmation/password prompting and makes the failure observable. This SSH helper is distinct from a polkit authorization agent.

Local reference: `lxqt-openssh-askpass(1)`, `ssh(1)` (environment).
