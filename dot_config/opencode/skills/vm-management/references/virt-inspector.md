# virt-inspector — identify operating systems in an image

`guestfs-tools`, `man virt-inspector`. `virt-inspector --format="$fmt" -a "$image"` returns XML for the detected roots, architecture, distribution, mountpoints and available application metadata. Add all component disks for a multi-disk guest, or use `/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-inspector -c "$uri" -d "$vm"` on the intended domain.

The package ships example XML and `virt-inspector.rng` at `/usr/share/doc/guestfs-tools/`. Check for an actual `<operatingsystem>` entry; missing fields do not prove the guest lacks a particular application. If no OS is detected, use [virt-filesystems](virt-filesystems.md) to distinguish unrecognized media from an empty disk.
