# guestfish — interactive or scripted guest filesystem access

`libguestfs`, `man guestfish`. Use read-only attachment by default. For a recognized OS:

```sh
guestfish --ro --format="$fmt" -a "$image" -i cat /etc/os-release
```

If inspection cannot find a root, launch without `-i`:

```sh
guestfish --ro --format="$fmt" -a "$image" <<'EOF'
run
list-filesystems
inspect-os
EOF
```

Use the discovered guest device in `mount-ro DEVICE /` before `ls /`; do not assume `/dev/sda1` is the root. For multi-disk systems repeat `-a` in guest order and specify each disk's known format. To select disks by system domain, use a single authorized command, e.g. `/usr/bin/pkexec --disable-internal-agent /usr/bin/guestfish --ro -c qemu:///system -d "$vm" -i cat /etc/os-release`. For an approved offline edit use `--rw` only on an exclusive disk with a recovery copy; explicitly `sync`, exit and reopen read-only to verify. A host shell path and a path interpreted by guestfish refer to different filesystems.

### Extract and verify a file without a FUSE mount

On a consistent image with a recognized OS, set `guest_path` to an absolute guest file and `new_file` to an unused private host path:

```sh
guestfish --ro --format="$fmt" -a "$image" -i download "$guest_path" "$new_file"
guestfish --ro --format="$fmt" -a "$image" -i checksum sha256 "$guest_path"
sha256sum "$new_file"
```

Compare the digest fields before using the file. For several reads, start `guestfish --ro --format="$fmt" -a "$image" -i` once and issue `mountpoints`, `ll /`, `download` and `checksum` at its prompt. This avoids launching the appliance for each operation.

### Recover when `-i` selects no root or multiple roots

Start without `-i`, then `run`, `list-partitions`, `lvs`, `list-filesystems`, `inspect-os`. For each reported root, `inspect-get-product-name ROOT` and `inspect-get-mountpoints ROOT` distinguish installations. Mount the intended root first, then its required submounts parent-first with `mount-ro`; confirm `mountpoints` before extracting `/boot` or `/var`. No OS root is expected on a data disk: select the filesystem by device, type and contents instead. For encryption obtain the authorized key and use the tool's supported private key input, not command-line plaintext. If `run` itself fails, diagnose the appliance with [libguestfs-test-tool](libguestfs-test-tool.md).
