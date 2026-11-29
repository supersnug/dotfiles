# virt-resize — resize by copying to a second disk

Discover the partition and any LVM layers with `virt-filesystems --all --long -a "$image"`. Allocate a **separate empty** larger output first, e.g. `qemu-img create -f qcow2 "$new_disk" 60G` if that is the approved size and the path is unused.

```sh
virt-resize --dry-run --format "$fmt" --output-format qcow2 \
  --expand "$partition" "$image" "$new_disk"
```

Check the plan, especially whether the contained filesystem can expand. Repeat without `--dry-run` to populate the destination; confirm partition and filesystem sizes there. LVM volumes and unsupported filesystems may still need guest-side growth. Preserve the original until the new disk boots with the intended firmware and data. See `man virt-resize`.

If the expanded partition contains a PV, use `virt-filesystems --all --long` to identify the actual LV. Where supported, include `--lv-expand "$lv"` along with `--expand "$partition"` in the dry run. Check which partition, PV, LV and filesystem the plan will grow. Leave unrelated LVs unchanged. Check the output with `virt-filesystems --format=qcow2 -a "$new_disk" --all --long` and `virt-df --format=qcow2 -a "$new_disk"`; partition growth alone need not increase usable root space.

To switch over, save the inactive domain XML and keep the guest off. Preview a [virt-xml](virt-xml.md) edit for the exact target, preserving its bus, format and boot order. Verify the new source in inactive XML before first boot. If boot verification fails, shut down before restoring the prior definition; keep any data written after cutover separate.
