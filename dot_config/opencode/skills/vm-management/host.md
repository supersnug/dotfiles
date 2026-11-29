# Host configuration: system QEMU on CachyOS

Manage domains through the local system libvirt connection, `qemu:///system`. The VM process is the x86_64 `qemu-system` emulator with KVM acceleration. Modular system daemons manage its lifecycle and related resources. User tools, QEMU and root-only admin sockets use different credentials: listing a guest does not imply shell access to its disk files.

## Resolve the target at execution time

```sh
uri=qemu:///system
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" list --all         # include powered-off guests
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" pool-list --all    # named storage resources on this connection
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" net-list --all     # managed networks, not necessarily every NIC source
```

Set `vm` from the requested guest's name or UUID. If the target is ambiguous, ask rather than selecting the first row. For a new install, check that the proposed name and output volumes are unused. If a desktop frontend and the CLI disagree, compare their explicit URIs: a per-user session sees a different inventory. Use [desktop elevation](authentication.md) for the system CLI.

| Need | Discover it on this host |
|---|---|
| Boot firmware, writable variables, devices, graphics | `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" dumpxml "$vm"`; for a persistent domain compare `dumpxml --inactive "$vm"`. Firmware descriptors: `/usr/share/qemu/firmware/`; packaged OVMF: `/usr/share/edk2/x64/`. Use the domain's actual NVRAM path in a backup. |
| Disk sources and recovery dependencies | `domblklist "$vm" --details`, `snapshot-list "$vm" --tree`, `checkpoint-list "$vm"` on the same URI. Inspect snapshots and, offline, each backing chain. A CD-ROM source can be an overlay too. |
| Network, DHCP and bridge | `domiflist "$vm"`; for an interface of type `network`, inspect its source with `net-dumpxml "$net"`. Libvirt manages its own dnsmasq files under `/var/lib/libvirt/dnsmasq/`. A NIC of type `bridge` need not correspond to a libvirt network. |
| Pool directory versus attached volume | `pool-dumpxml "$pool"` identifies the backend and target; `vol-list "$pool" --details` shows its catalog. Match the domain's actual source. |
| Process or socket behind an error | `systemctl list-sockets --all 'virt*.socket'`; [virt-admin](references/virt-admin.md) maps operations to the nine configured endpoints. A listening socket with an idle service is normal. |

## Local sources

- **libvirt:** `pacman -Ql libvirt` locates `virsh`, `virt-admin`, systemd units and `/usr/share/libvirt/schemas/`. Driver settings for launching VMs live in `/etc/libvirt/qemu.conf`; RPC settings live in `/etc/libvirt/<daemon>.conf`. `/usr/share/doc/libvirt/html/kbase/` includes `backing_chains.html`, `live_full_disk_backup.html`, `locking.html` and `virtiofs.html`.
- **Provisioning:** `virt-install` supplies `virt-install`, `virt-clone`, `virt-xml`; `virt-manager` supplies the desktop frontend. `libosinfo` tools query records installed by `osinfo-db`.
- **Guest filesystems:** `guestfs-tools` supplies inspectors, customizers and builders. `libguestfs` supplies `guestfish`, FUSE mounts, transfer wrappers and `virt-rescue`; appliance inputs are in `/usr/lib/guestfs/supermin.d/`. Language bindings are separate packages.
- **Block images:** `qemu-img` supplies `qemu-img`, `qemu-io`, `qemu-nbd` and `qemu-storage-daemon`. These work on block data; they do not update the domain definition. `qemu-system-x86` supplies the emulator. `virtiofsd` is at `/usr/lib/virtiofsd`, outside the usual shell `PATH`.

For current versions use `pacman -Q libvirt qemu-system-x86 qemu-img virt-install guestfs-tools libguestfs`; for one executable use `pacman -Qo /path/to/executable`. A packaged binary does not establish that its driver is configured.
