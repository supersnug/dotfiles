# virt-filesystems — map guest storage

Run `virt-filesystems --format="$fmt" -a "$image" --all --long --uuid -h` to show partitions, block devices, LVM and filesystems. One path may occur on several rows with different types; choose by type, filesystem and size, not row order. Add all disks before interpreting incomplete LVM volumes.

Use the result to choose what to mount or resize. This view is from the appliance; `vda` in libvirt XML need not appear under the same kernel name here. For free space **inside** filesystems see [virt-df](virt-df.md). Package: `guestfs-tools`; local reference: `man virt-filesystems`.

For a resize, trace the layers separately on the same offline disk set:

```sh
virt-filesystems --format="$fmt" -a "$image" --partitions --long
virt-filesystems --format="$fmt" -a "$image" --physical-volumes --volume-groups --logical-volumes --long
virt-filesystems --format="$fmt" -a "$image" --filesystems --long --uuid
```

A partition containing an LVM PV is not the mountable root. Increasing it can add space to a VG while leaving the LV and filesystem unchanged. Use byte sizes (omit `-h`) for before/after comparisons; record UUIDs to match the guest's mount configuration.
