# virt-ls — locate paths before extracting them

Use `virt-ls -l --format="$fmt" -a "$image" /etc` for a guest directory listing. Use `-R` for recursive listing of a selected subtree; starting at `/` can produce large output. Choose full guest paths from the listing for [virt-cat](virt-cat.md) or [virt-copy-out](virt-copy-out.md).

If an expected directory is empty, verify root detection and whether it resides on a separate disk/mount. `man virt-ls` documents extended listings and checksums.
