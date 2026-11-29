# virt-drivers — infer boot and device requirements

`virt-drivers --format "$fmt" -a "$image"` emits XML describing detected OS roots and, where supported, bootloader, kernel and drivers. This helps choose firmware and a disk bus when importing an image without its domain metadata.

Check which fields were actually emitted before assuming virtio or UEFI support. Prefer matching original domain XML if available; this utility cannot reconstruct every device or the guest's writable NVRAM. See `man virt-drivers`.
