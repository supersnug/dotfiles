# virt-sparsify — reclaim host allocation from unused guest space

Copy mode keeps the source: `virt-sparsify --format "$fmt" --convert qcow2 "$image" "$new_disk"`. Ensure source consistency, a genuinely unused destination (existing output can be overwritten), and adequate scratch and output space. This processes filesystem free space; it does not shrink virtual disk capacity.

Compare allocated size with `du -h` and virtual size with `qemu-img info`. Verify expected guest files and filesystem usage on the result; raw bytes in free space may differ. Do not switch to `--in-place` as an automatic workaround for low free space. See `man virt-sparsify`.
