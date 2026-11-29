# qemu-bridge-helper — identify a guest's TAP attachment

`qemu-common` ships `/usr/lib/qemu/qemu-bridge-helper`, outside the shell's normal `PATH`. QEMU can invoke it to open a TAP, attach it to an existing Linux bridge, and return the file descriptor to the emulator. It is a short-lived helper; it is not the owner of every VM TAP or a bridge daemon.

Check `pacman -Qo /usr/lib/qemu/qemu-bridge-helper /etc/qemu/bridge.conf` and the bridge backend in `man qemu-system-x86_64`. `/etc/qemu/bridge.conf` is the helper's bridge access list, not the source of guest IP addresses or bridge creation. Identify the requested bridge from the VM's existing network definition. Verify its type with `ip -d link show dev "$br"` and the expected TAP with `bridge link show master "$br"`. A bridge ACL denial differs from a missing bridge or a guest-side DHCP failure; do not loosen helper permissions to test that distinction.

For a libvirt-managed VM, identify the guest interface and owner via [libvirt networking](virtnetworkd.md) before attributing a TAP to this helper. An absent helper process after guest startup is expected.
