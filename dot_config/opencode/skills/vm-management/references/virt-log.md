# virt-log — read logs without booting the guest

`virt-log --format="$fmt" -a "$image" | less` reads supported guest log sources including Linux journals. Use it on a consistent disk set to investigate the last boot, before modifying the guest. Look for the first relevant error and its timestamp; a stale journal may describe an earlier boot.

Host QEMU startup errors instead belong in the driver's journal or domain log. For known text logs use `virt-cat`; `virt-tail` follows specific files. See `man virt-log`.
