# virt-tar-out — archive a guest directory on the host

`virt-tar-out -a "$image" /etc "$new_tar"` writes a host tar archive from the guest's `/etc`. Choose a new private file; the result can include sensitive configuration. `tar -tf "$new_tar"` verifies archive structure without extracting over host files.

Use this `libguestfs` wrapper to transfer a tree, not as an image backup: partition tables, boot records and files outside the selected directory are excluded. See `man virt-tar-out`.
