# libvirt-ssh-proxy — select a guest as an SSH destination

The packaged `/etc/ssh/ssh_config.d/30-libvirt-ssh-proxy.conf` matches `qemu/*`, `qemu:system/*` and `qemu:session/*`. Check the packaged rule offline: `ssh -G -F /etc/ssh/ssh_config.d/30-libvirt-ssh-proxy.conf qemu:system/example | grep -E '^proxy(command|usefdpass) '`. This prints the selected helper and descriptor-passing setting; it does not connect or test guest identity.

For a real target, establish the domain and connection through the [authorized system libvirt client](../authentication.md). SSH invokes the helper under the caller's identity; a successful elevated inventory does not grant the ordinary SSH process the same access. Distinguish a failure selecting the domain or reaching the guest transport from a subsequent guest host-key or login failure. The helper is not a standalone SSH server.
