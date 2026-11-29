# virt-format — erase a disk and create an empty filesystem

This is destructive even without `--wipe`. For a **new, disposable** qcow2 container intentionally allocated for this purpose, `virt-format --format=qcow2 -a "$blank" --partition=gpt --filesystem=ext4` initializes partitioning and an empty filesystem. Check `qemu-img info --backing-chain` first: an empty-looking overlay can still expose valuable backing data.

Never select an attached volume based on extension. Identify the exact target, confirm erasure if it contains data, and check the result with `virt-filesystems --all --long -a "$blank"`. For a filesystem populated from a directory use `virt-make-fs`. See `man virt-format`.
