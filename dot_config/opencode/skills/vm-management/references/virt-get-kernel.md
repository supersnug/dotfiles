# virt-get-kernel — extract a boot kernel and initramfs

`virt-get-kernel --format "$fmt" -a "$image" --output "$outdir"` writes host files to the specified directory. Choose a new empty directory. If several kernels are installed, the tool chooses the highest version; this may differ from the bootloader default.

Check the printed output names and identify the extracted files with `file`. To collect a specific older pair, list `/boot` in the guest and extract by name with `virt-copy-out`. See `man virt-get-kernel`.
