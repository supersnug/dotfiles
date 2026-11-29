# virt-tar-in — unpack a host archive inside the guest

Review `tar -tvf "$archive"` for expected names, links, permissions and layout. Choose an existing staging directory **inside** the stopped guest. `virt-tar-in -a "$image" "$archive" /var/tmp` extracts archive members relative to it; colliding paths can be replaced.

Check the intended subtree with `virt-ls`. Use a trusted archive and the offline write precautions from the entry page; extracting an entire archive at `/` is not a routine restore. See `man virt-tar-in` (`libguestfs`).
