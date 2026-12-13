# Local utility index

Each link opens one utility reference for managing guests on this host's [system QEMU/KVM configuration](host.md). Groups follow pacman's package ownership. For version-specific options use `man TOOL`, `TOOL --help` or `virsh help SUBCOMMAND`.

### libvirt — clients and specialized helpers

- [virsh](references/virsh.md) — domains, persistent/live state, snapshot inventory, pools, volumes and virtual networks
- [virt-admin](references/virt-admin.md) — choose among nine local daemon endpoints; inspect clients, worker saturation, limits and logging
- [virt-host-validate](references/virt-host-validate.md) — KVM readiness
- [virt-xml-validate](references/virt-xml-validate.md) — XML schemas
- [virt-qemu-qmp-proxy](references/virt-qemu-qmp-proxy.md) — QMP diagnostic access
- [virt-pki-validate](references/virt-pki-validate.md), [virt-pki-query-dn](references/virt-pki-query-dn.md) — check libvirt TLS material and identify a certificate's distinguished name
- [virt-qemu-sev-validate](references/virt-qemu-sev-validate.md) — verify an AMD SEV/SEV-ES launch measurement; [virt-qemu-run](references/virt-qemu-run.md) — run an independent, disposable QEMU guest

### libvirt — daemon owning the operation

- [virtqemud](references/virtqemud.md), [virtlogd](references/virtlogd.md), [virtlockd](references/virtlockd.md) — VM lifecycle, logging, locking
- [virtnetworkd](references/virtnetworkd.md), [virtnwfilterd](references/virtnwfilterd.md), [virtinterfaced](references/virtinterfaced.md) — virtual networks, NIC filters, interface API
- [virtstoraged](references/virtstoraged.md), [virtsecretd](references/virtsecretd.md), [virtnodedevd](references/virtnodedevd.md) — volumes, storage credentials, host devices
- [virtproxyd](references/virtproxyd.md) — route incoming management RPCs to the owning modular daemon

### virt-install and virt-manager

- [virt-install](references/virt-install.md) — install or import; [virt-clone](references/virt-clone.md) — duplicate; [virt-xml](references/virt-xml.md) — edit a device or definition
- [virt-manager](references/virt-manager.md) — desktop connection and graphical console

### guestfs-tools — offline guest tasks

- Identify storage and OS: [virt-filesystems](references/virt-filesystems.md), [virt-df](references/virt-df.md), [virt-alignment-scan](references/virt-alignment-scan.md), [virt-inspector](references/virt-inspector.md), [virt-drivers](references/virt-drivers.md)
- Read, compare and extract: [virt-ls](references/virt-ls.md), [virt-cat](references/virt-cat.md), [virt-diff](references/virt-diff.md), [virt-log](references/virt-log.md), [virt-tail](references/virt-tail.md), [virt-get-kernel](references/virt-get-kernel.md)
- Edit or prepare a clone: [virt-edit](references/virt-edit.md), [virt-customize](references/virt-customize.md), [virt-sysprep](references/virt-sysprep.md), [virt-win-reg](references/virt-win-reg.md)
- Create/change filesystems: [virt-format](references/virt-format.md), [virt-make-fs](references/virt-make-fs.md), [virt-resize](references/virt-resize.md), [virt-sparsify](references/virt-sparsify.md)
- Build and publish templates: [virt-builder](references/virt-builder.md), [virt-builder-repository](references/virt-builder-repository.md), [virt-index-validate](references/virt-index-validate.md)

### libguestfs — appliance, mounts, transfers and recovery

- [libguestfs](references/libguestfs.md) — library/API; [guestfish](references/guestfish.md) — shell and scripted calls
- [guestmount](references/guestmount.md), [guestunmount](references/guestunmount.md) — FUSE access and complete cleanup
- [virt-copy-in](references/virt-copy-in.md), [virt-copy-out](references/virt-copy-out.md), [virt-tar-in](references/virt-tar-in.md), [virt-tar-out](references/virt-tar-out.md) — host/guest transfers
- [virt-rescue](references/virt-rescue.md) — rescue shell; [libguestfs-test-tool](references/libguestfs-test-tool.md) — isolate appliance failures; [libguestfs-make-fixed-appliance](references/libguestfs-make-fixed-appliance.md) — prebuild appliances

### qemu-img and qemu-system-x86

- [qemu-img](references/qemu-img.md) — image format, chain, size and conversion; [qemu-io](references/qemu-io.md) — block diagnostics
- [qemu-nbd](references/qemu-nbd.md), [qemu-storage-daemon](references/qemu-storage-daemon.md) — block exports
- [qemu-system-x86_64](references/qemu-system-x86_64.md) — reconcile emulator, firmware and libvirt capabilities

### Companion utilities

See also [VM networking](#vm-networking) for guest-specific network devices and transports.

- `libosinfo`: [osinfo-query](references/osinfo-query.md), [osinfo-detect](references/osinfo-detect.md), [osinfo-install-script](references/osinfo-install-script.md) — profiles, media, unattended installation
- `virtiofsd`: [virtiofsd](references/virtiofsd.md) — host directory sharing
- `supermin`: [supermin](references/supermin.md) — appliance construction

### NBD block exports

- Identify the export and its capabilities: [nbdinfo](references/nbdinfo.md). Read a small byte range: [nbddump](references/nbddump.md). Query a single connection programmatically: [nbdsh](references/nbdsh.md).
- Copy an export into a raw image: [nbdcopy](references/nbdcopy.md). Present it as a local file without copying: [nbdfuse](references/nbdfuse.md).
- Check for holes or request discard: [nbddiscard](references/nbddiscard.md). Check or write zeroes: [nbdzero](references/nbdzero.md).

### SPICE clients

`spice` supplies the server library used by QEMU; `spice-gtk` ships these three client commands. Choose by task: [spicy](references/spicy.md) for a graphical console, [spicy-screenshot](references/spicy-screenshot.md) for a single PPM frame, [spicy-stats](references/spicy-stats.md) for channel traffic. For folder sharing inside the guest see [spice-webdavd](references/spice-webdavd.md).

### VM networking

- **Guest NIC or missing lease:** [virtnetworkd](references/virtnetworkd.md) for a libvirt-managed network, [qemu-bridge-helper](references/qemu-bridge-helper.md) for a QEMU bridge ACL or TAP attachment, [vdpa](references/vdpa.md) for accelerated virtio device provisioning.
- **Guest SSH or libvirt over SSH:** [libvirt-ssh-proxy](references/libvirt-ssh-proxy.md) selects a guest; [virt-ssh-helper](references/virt-ssh-helper.md) connects a management client to libvirt. For SSH over a guest vsock, check the host [systemd-ssh-proxy](references/systemd-ssh-proxy.md), guest [systemd-ssh-generator](references/systemd-ssh-generator.md) and console hint from [systemd-ssh-issue](references/systemd-ssh-issue.md).
- **Viewer folder sharing:** [spice-webdavd](references/spice-webdavd.md) for WebDAV through the SPICE guest channel.
- **VDE topology and management:** [vde_switch](references/vde_switch.md), [vde_router](references/vde_router.md), [vdeterm](references/vdeterm.md), [unixcmd](references/unixcmd.md), [vdecmd](references/vdecmd.md).
- **VDE attachments:** [vde_plug2tap](references/vde_plug2tap.md), [vdetap / libvdetap.so](references/vdetap.md) (`vdetaplib` manual), [vde_pcapplug](references/vde_pcapplug.md), [vde_plug](references/vde_plug.md).
- **VDE links and transports:** [dpipe](references/dpipe.md), [wirefilter](references/wirefilter.md), [vde_autolink](references/vde_autolink.md), [vde_cryptcab](references/vde_cryptcab.md), [vde_over_ns](references/vde_over_ns.md).
