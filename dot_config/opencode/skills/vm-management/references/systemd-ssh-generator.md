# systemd-ssh-generator — identify a guest's socket-activated SSH listener

Inside the guest, inspect `systemctl list-sockets --all` and `ss -l -A vsock` for the expected socket. Use `systemctl cat "$socket_unit"` on the unit identified there. On a supported VM with `sshd` installed, the generator can bind SSH on AF_VSOCK port 22; generated units and overrides determine the effective listener.

A listening socket with no running per-connection SSH process can be normal before activation. A TCP listener alone does not establish vsock availability. If the socket is absent, check guest vsock support, generator settings and the current boot journal before changing `sshd_config`. `man systemd-ssh-generator` describes the kernel-command-line controls and matching service template.
