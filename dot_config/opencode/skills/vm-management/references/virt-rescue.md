# virt-rescue — boot a rescue appliance beside the guest disk

Start with `virt-rescue --ro --format="$fmt" -a "$image" -i`. The interactive shell's `/` is the appliance; inspected guest filesystems are under `/sysroot`. Use `lsblk -f` and `findmnt` inside the appliance to check what is actually mounted.

If automatic inspection fails, omit `-i` and inspect devices first. Filesystem repair normally requires an unmounted target and writable attachment: exit the read-only session, confirm exclusive access to a recoverable copy, then open that copy with `--rw` without automounting it. Verify repair output and reopen read-only afterwards. Package: `libguestfs`, `man virt-rescue`.
