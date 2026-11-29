# systemd-ssh-proxy — inspect SSH transport selection for a guest

On the host, `/etc/ssh/ssh_config.d/20-systemd-ssh-proxy.conf` supplies OpenSSH rules for AF_VSOCK and Unix sockets. `ssh -G -F /etc/ssh/ssh_config.d/20-systemd-ssh-proxy.conf vsock/42 | grep -E '^proxy(command|usefdpass) '` tests the packaged rule with an illustrative context ID, offline. Obtain the real guest's current CID from its running definition or console rather than reusing an old one.

A vsock endpoint uses a CID and port instead of an IP route. Verify the intended guest and its [listener](systemd-ssh-generator.md) before investigating guest SSH authentication. An IP firewall change will not create a missing vsock endpoint. See `man systemd-ssh-proxy`.
