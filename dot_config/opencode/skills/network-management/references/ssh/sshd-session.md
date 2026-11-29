# sshd-session — recognize per-connection server processes

`sshd` invokes `/usr/lib/ssh/sshd-session` to handle a connection. Seeing this name in a process listing or journal is expected. The listener belongs to the master daemon; a session process is not evidence of an extra listening port or a successful login.

When the client reports that it authenticated and then disconnects, inspect the journal for that connection's requested shell, forced command or SFTP subsystem. Compare [sshd](sshd.md) `-T -C` output for the exact user and client address. If execution of the helper itself failed, check package consistency (`pacman -Qkk openssh`) and the configured `SshdSessionPath`; invoking the helper by hand does not simulate an SSH session.

Local reference: `sshd_config(5)` (`SshdSessionPath`), `sshd(8)`.
