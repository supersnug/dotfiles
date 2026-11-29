# virt-diff — compare two guest filesystem views

`virt-diff --checksum -a "$before" -A "$after"` compares matching guest files between two consistent, trusted images. Lowercase `-a` adds disks to the **before** set; uppercase `-A` adds disks to the **after** set. Keep the order within each set and specify known formats with `--format` before the respective image when necessary.

Use the changed paths to verify a customization. This is not a block-for-block comparison: partition gaps, boot sectors and unused space are outside its view. For identical visible block content use `qemu-img compare`. See `man virt-diff`.
