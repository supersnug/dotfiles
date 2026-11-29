# virt-df — measure guest filesystem use

`virt-df -h --format="$fmt" -a "$image"` reports used/available blocks per discovered filesystem. Use `--csv` without `-h` for machine-readable output. Specify the disk or domain deliberately; bare `virt-df` can enumerate many domains. For a disk spanning a volume group supply the other member drives too.

Compare with `qemu-img info` for host allocation: 5 GiB free inside a guest does not mean 5 GiB has been returned to its host pool. See `man virt-df` (`guestfs-tools`).
