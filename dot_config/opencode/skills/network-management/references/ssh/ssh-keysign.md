# ssh-keysign — host-based authentication helper

This OpenSSH client helper signs with a **local host key** for `HostbasedAuthentication`. It is separate from the normal public-key user login path and from verifying a server in `known_hosts`.

If host-based authentication is specifically intended, inspect the client policy using `ssh -G files.example.net` and check the global `/etc/ssh/ssh_config` and its includes for `EnableSSHKeysign`. The helper is disabled by default; the global client setting gates access. On the receiving side, check the corresponding `HostbasedAuthentication` policy with [sshd](sshd.md).

`pacman -Qkk openssh` can check the packaged helper's metadata if a helper permission error is reported. Let `ssh` invoke `/usr/lib/ssh/ssh-keysign`; fetching a host private key into a user's session is unnecessary. For an ordinary user-key rejection use [ssh-add](ssh-add.md) instead.

Local reference: `ssh-keysign(8)`, `ssh_config(5)`.
