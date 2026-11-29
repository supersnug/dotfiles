# virtiofsd — share a host directory with a guest

This binary is **`/usr/lib/virtiofsd`**, selected by `/usr/share/qemu/vhost-user/50-virtiofsd.json`; it need not be on `PATH`. `/usr/lib/virtiofsd --help` and `/usr/share/doc/virtiofsd/README.md` match the installed Rust implementation.

For a libvirt-managed VM use a filesystem device with `driver type='virtiofs'`, the exact host source directory and a target **mount tag**, plus appropriate shared memory backing for the VM. Restrict the export to the intended directory. Review inactive domain XML before boot; in a supporting Linux guest `mount -t virtiofs "$tag" "$guest_mountpoint"` uses the tag, not the host path. Verify with `findmnt` inside the guest. Do not start another daemon manually for a device libvirt already owns.
