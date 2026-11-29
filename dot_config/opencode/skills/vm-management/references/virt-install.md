# virt-install — provision or import a domain

`virt-install` package, `man virt-install`. Set `uri=qemu:///system`. Choose an unused VM name, an active network and a file storage pool with headroom. Set `os_id` from `osinfo-query os` for the intended guest OS. For the example UEFI install, check `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c "$uri" domcapabilities --virttype kvm --arch x86_64` for firmware support. This query requires the normal connection.

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-install --connect "$uri" --name "$name" --memory 4096 --vcpus 4 \
  --osinfo "$os_id" --boot uefi --disk "pool=$pool,size=30,format=qcow2" \
  --network "network=$net,model=virtio" --cdrom "$iso" --noautoconsole --print-xml --dry-run
```

Review disk placement, firmware, graphics and NIC. To install with the reviewed arguments, omit `--print-xml --dry-run`; keep `--noautoconsole` so the elevated installer does not launch a desktop viewer. Ensure the hypervisor can read the ISO, not just the shell user. For an existing bootable image use `--import` instead of `--cdrom` and `--disk "path=$image,format=$fmt"` instead of allocating a blank volume. Work from an independent writable copy if the original must be preserved. Verify `dominfo`, `domblklist` and the installer/guest console; a defined VM alone is not a completed OS installation.

**Choosing the installer path.** `--cdrom` boots the ISO's own bootloader. For a supported installation tree, `--location "$tree"` lets virt-install load the installer kernel and pass `--extra-args`; that is where guest-specific serial installer parameters belong. `--graphics none` removes the graphical fallback, so establish installer and guest serial-console support before selecting it. For graphical installation use the system connection and [virt-manager](virt-manager.md).

**Import failures.** Preserve the source guest's BIOS/UEFI mode, disk controller and writable variables when available. An import that reaches a firmware shell may have the wrong boot device or firmware; an image that boots but cannot find root may lack a driver for the selected disk bus. Check inactive XML and [virt-drivers](virt-drivers.md) before modifying the disk. After an interrupted install inspect the domain and pool first: a defined guest or allocated volume can survive a failed run.
