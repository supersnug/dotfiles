# virtlockd — diagnose disk ownership conflicts

Read `systemctl status virtlockd.socket` and `journalctl -b -u virtlockd`. Identify the reported resource and compare with `virsh domblklist` for other guests and with processes exporting or mounting that file. Also distinguish a QEMU image lock error from libvirt lock-manager errors.

A lock failure can be the only thing preventing a second writer. Do not remove locks, restart the daemon or force sharing until owners and chain dependencies are accounted for. See `man 8 virtlockd`.

For a file source resolve the canonical path with `readlink -e "$image"`; with appropriate permissions `lsof -- "$image"` can identify a QEMU process, NBD server or offline editor still holding it. Check backing dependencies as well: two differently named overlays can share the same base. An empty process listing from an unprivileged user is not proof the disk is free.

Inspect the configured `lock_manager` in `/etc/libvirt/qemu.conf` and `/usr/share/doc/libvirt/html/kbase/locking.html` before attributing a QEMU image-lock error to this daemon. `virtlockd:///system` in [virt-admin](virt-admin.md) identifies daemon clients; it is not a per-file ownership table. After the confirmed owner releases the file normally, recheck the original operation.
