# libguestfs — the appliance and API

The library boots a small QEMU appliance, attaches the supplied drives there and executes filesystem calls via `guestfsd`. Inspect a disk without booting the installed guest or mounting its filesystems in the host kernel. Local sources: `man 3 guestfs`, `man guestfs-recipes`, `/usr/include/guestfs.h` and `/usr/lib/guestfs/supermin.d/`.

For one-off tasks use [guestfish](guestfish.md). In a C integration use `guestfs_create`, `guestfs_add_drive_opts` (read-only and explicit format), `guestfs_launch`, then `guestfs_list_filesystems` or `guestfs_inspect_os`; mount the intended root and any needed submounts before filesystem calls. Check errors at each stage, release returned allocations per the local API manual and `guestfs_close` on every path. For writes, also check `guestfs_shutdown` before closing so writeback failures are visible.

`libvirt-python` does not provide `import guestfs`. Check `pacman -Q python-libguestfs` before choosing Python. If appliance startup itself fails, isolate it with [libguestfs-test-tool](libguestfs-test-tool.md) before blaming the guest image.
