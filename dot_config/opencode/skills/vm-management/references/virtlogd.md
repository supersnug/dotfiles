# virtlogd — preserve QEMU logging

Check `systemctl status virtlogd.socket virtlogd.service` and `journalctl -b -u virtlogd` when QEMU cannot open its managed log. Distinguish the logging daemon's own errors from guest-specific messages in `/var/log/libvirt/qemu/`.

The daemon holds guest log descriptors. Avoid stopping it with active guests to force rotation; consult `man 8 virtlogd` for supported lifecycle operations.

To correlate a launch attempt, read the `Name` field from `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" dominfo "$vm"` (the caller may have supplied a UUID). Read the tail of `/var/log/libvirt/qemu/<name>.log` with appropriate access; compare timestamps to `journalctl -b -u virtlogd -u virtqemud --since '10 minutes ago'`. A QEMU line about an unreadable image calls for inspecting that path, whereas a failure to open the managed log calls for checking the log directory, free space and logging socket.

For the logging service's own RPC clients select `virtlogd:///system` in [virt-admin](virt-admin.md). Changing its daemon debug filters does not enable verbose logging inside the guest.
