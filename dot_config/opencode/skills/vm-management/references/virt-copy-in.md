# virt-copy-in — put host files into an offline guest

`virt-copy-in -a "$image" "$hostfile" /var/tmp` takes the **host source first** and an existing **guest destination directory last**. This writes the source basename under `/var/tmp`. Inspect any existing guest file before allowing replacement; use an exclusive offline disk.

Read the resulting guest file back with `virt-cat` (or retrieve it with `virt-copy-out` for a checksum). For an exact different destination filename use `virt-customize --upload FILE:DEST`. This tool ships with `libguestfs`; see `man virt-copy-in`.
