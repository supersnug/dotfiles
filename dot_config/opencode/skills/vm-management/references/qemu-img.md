# qemu-img — operate on offline block images

`qemu-img`: `/usr/bin/qemu-img`, `man 1 qemu-img`. A disk's virtual size, allocated host space and space available *inside* a guest are different measurements.

```sh
qemu-img info -f "$fmt" --backing-chain --output=json "$image"
```

Start from the **current** source returned by `virsh domblklist`, resolving relative backing names from each overlay's directory. Check format, encryption, external data files and snapshots. A file named after the VM can be a backing file rather than the top. If the image is busy or unreadable, identify the owner; do not force shared access. Use a consistent offline source for the following recipes, with separate, unused destinations:

| Goal | Command | Verify |
|---|---|---|
| Create empty disk | `qemu-img create -f qcow2 "$new" 20G` | `qemu-img info "$new"`; no partition/OS exists yet |
| Flatten visible data to an independent qcow2 | `qemu-img convert -p -f "$fmt" -O qcow2 "$image" "$new"` | `qemu-img info --backing-chain "$new"`; `qemu-img compare -f "$fmt" -F qcow2 "$image" "$new"` must exit 0. This copies the current view, not snapshot history or NVRAM. |
| Create an overlay on an immutable base | `qemu-img create -f qcow2 -F "$fmt" -b "$absolute_base" "$new"` | Inspect the chain before use. Keep the base unchanged for the overlay's lifetime. |
| Check container integrity | `qemu-img check -f qcow2 "$image"` | Inspect exit status and reported errors. This does not check the guest filesystem. Repair flags modify the image. |
| Grow an exclusive offline qcow2 | `qemu-img resize -f qcow2 "$image" +5G` | Verify virtual size, then extend guest partition/LVM/filesystem as appropriate. For a copy-based workflow see [virt-resize](virt-resize.md). |

Shrinking a container first can truncate guest data. `commit` writes through to a backing image; unsafe `rebase -u` changes the interpretation of existing blocks without checking them. Neither is a routine way to move or flatten an image. Coordinate libvirt-managed chains through libvirt.

**Plan a conversion.** `qemu-img measure -f "$fmt" -O qcow2 "$image"` estimates required and fully allocated output sizes for that conversion. Compare against free space on the *destination filesystem*; quotas and simultaneous writes also matter. Sparse qcow2 allocation can grow substantially after first boot. `qemu-img map -f "$fmt" --output=json "$image"` identifies allocated ranges and chain depth; it does not tell which guest files own them.

**Interpret failures.** For `compare`, exit 1 means images differ; higher status codes indicate an operational error rather than a proven difference. `check` exit 2 means corruption, 3 means leaked clusters without corruption, and 63 means the format lacks this check. Preserve the source and the output before considering repair. After an interrupted conversion verify source identity and free space and use a new destination rather than adopting a partial image. Before changing domain XML to use a verified standalone copy, confirm format, bus, and daemon access; retain the old chain until the guest passes a boot and data check.
