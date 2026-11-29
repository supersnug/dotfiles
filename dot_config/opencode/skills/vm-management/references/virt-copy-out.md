# virt-copy-out — extract files to the host

`libguestfs` installs this guestfish wrapper. `virt-copy-out -a "$image" /etc/fstab "$outdir"` copies the guest file into an **existing host directory**. For an entire tree pass the absolute guest directory in place of `/etc/fstab`. Use a new private destination to avoid overwriting a same-named host file.

Check `"$outdir/fstab"` and the command status. For a tar stream preserving a tree instead, use [virt-tar-out](virt-tar-out.md). `man virt-copy-out` describes passing additional guestfish options.
