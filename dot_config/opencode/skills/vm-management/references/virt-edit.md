# virt-edit — change a specific offline guest file

Read the file with `virt-cat` first. For an interactive change on an exclusive offline copy, `virt-edit --format="$fmt" -a "$image" -b .before-edit /etc/fstab` invokes the editor and leaves a sibling backup **inside the guest**. Pick an unused backup suffix. This is not a disk backup.

For a scripted substitution review the `-e` Perl expression and its expected match count first. Read the file back and validate syntax in context before boot (particularly UUIDs and mounts for `fstab`). See `man virt-edit`.
