# virt-make-fs — package a directory or tar into a data disk

`virt-make-fs --type=ext4 --format=qcow2 --partition=gpt "$srcdir" "$new_disk"` creates an image populated with the **contents** of a host directory. Select a new destination with sufficient space. `--size=+1G` requests additional free space beyond the calculated minimum.

List partitions with `virt-filesystems -a "$new_disk" --all --long`; mount the discovered filesystem read-only in guestfish to check its contents. This does not install a bootloader or an OS. See `man virt-make-fs`.
