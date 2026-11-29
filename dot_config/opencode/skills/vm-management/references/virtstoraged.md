# virtstoraged — libvirt storage pools and volumes

`/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" pool-list --all --details` checks the API path. For an inaccessible volume inspect the specific pool's XML, target path permissions and `journalctl -b -u virtstoraged`. The daemon manages storage pools; a regular file accessible to the shell can still be inaccessible to QEMU.

### A file exists but libvirt cannot find the volume

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" pool-info "$pool"
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" pool-dumpxml "$pool"
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" vol-list "$pool" --details
```

For a directory pool verify that the configured target exists on the **intended mount**, using `findmnt -T "$pool_path"` and `df -h "$pool_path"`. A missing external mount can leave an empty directory on the root filesystem; do not allocate a replacement volume there. If the correct mounted directory is active and a file was added outside libvirt, `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c "$uri" pool-refresh "$pool"` then `vol-path --pool "$pool" "$vol"` verifies discovery. `namei -l "$image"` helps distinguish a missing file from a parent directory the QEMU account cannot traverse.

If a single pool is slow investigate its backing filesystem; if all pool queries hang inspect clients and worker queues at `virtstoraged:///system` with [virt-admin](virt-admin.md). Pool capacity can overlap for directory pools on the same filesystem; do not sum it as independent space. See `man 8 virtstoraged`.
