---
name: vm-management
description: Manage this CachyOS host's QEMU/KVM virtual machines with local CLI tools. Use for virsh, virt-admin, provisioning and cloning, domain XML, libvirt networks and pools, VDE switches, guest SSH/vsock and SPICE channels, snapshots, qcow2 images, guestfs-tools and libguestfs offline inspection or repair.
---

# VM management

Use local shell commands on this CachyOS host. No MCP. Manage x86_64 QEMU/KVM guests through **`qemu:///system`**. [Host configuration](host.md) explains socket activation, package layout and target discovery. [Utility index](utilities.md) maps tasks to individual references.

**Read tool references on demand.** If you know which tool you need, open its page directly. Otherwise, use the task table or utility index to select it. Read only the pages for tools you will use; follow another tool link only when the task calls for it. Do not preload the reference directory.

**Authentication:** This account needs desktop `pkexec` for **all system libvirt CLI access**, including inventory, previews and verification. Invoke the exact client once as `/usr/bin/pkexec --disable-internal-agent /usr/bin/TOOL …`, with the explicit system or daemon URI. Show the resolved command and target first; stop on denial or cancellation. [Authentication flow](authentication.md). Local help and operations on user-readable images alone need no libvirt elevation.

| Task | Start here |
|---|---|
| Find, start or shut down a VM; inspect storage, snapshots or virtual networking | [virsh](references/virsh.md) |
| Open a SPICE console, capture one display frame or measure channel traffic | [SPICE clients](utilities.md#spice-clients) |
| Inspect, copy, mount or verify an NBD block export | [libnbd tools](utilities.md#nbd-block-exports) |
| Check a remote libvirt TLS listener or its certificates | [virtproxyd](references/virtproxyd.md), [virt-pki-validate](references/virt-pki-validate.md) |
| Trace a guest NIC, virtual switch, SSH transport or SPICE shared folder | [VM networking utilities](utilities.md#vm-networking) |
| Diagnose a refused management connection, stuck client or busy daemon | [virt-admin](references/virt-admin.md): select the domain, network, storage or other owning daemon, then inspect its RPC server |
| Explain a VM launch failure | [virt-host-validate](references/virt-host-validate.md), [virtqemud](references/virtqemud.md), [virtlogd](references/virtlogd.md) |
| Install from media, import or clone | [virt-install](references/virt-install.md), [virt-clone](references/virt-clone.md), [osinfo-detect](references/osinfo-detect.md) |
| Preview device/config changes | [virt-xml](references/virt-xml.md), [virt-xml-validate](references/virt-xml-validate.md) |
| Inspect a backing chain, create, convert or grow an image | [qemu-img](references/qemu-img.md), [virt-resize](references/virt-resize.md) |
| Identify the installed OS, partitions, usage or boot failures | [virt-inspector](references/virt-inspector.md), [virt-filesystems](references/virt-filesystems.md), [virt-df](references/virt-df.md), [virt-log](references/virt-log.md) |
| Read, extract or mount guest files | [virt-cat](references/virt-cat.md), [virt-copy-out](references/virt-copy-out.md), [guestmount](references/guestmount.md) |
| Edit, customize or generalize a stopped guest | [virt-edit](references/virt-edit.md), [virt-customize](references/virt-customize.md), [virt-sysprep](references/virt-sysprep.md) |
| Inspect or repair a filesystem interactively; troubleshoot the appliance | [guestfish](references/guestfish.md), [virt-rescue](references/virt-rescue.md), [libguestfs](references/libguestfs.md), [libguestfs-test-tool](references/libguestfs-test-tool.md) |

## Before acting

1. Resolve the target with `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c qemu:///system list --all`. Use `uri`, `vm`, `pool` and `net` set from the requested target. A bare subcommand in a reference inherits the same elevated client and explicit URI.
2. For an existing guest, check `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" dominfo "$vm"`, `domblklist "$vm" --details`, `snapshot-list "$vm" --tree` and, for persistent domains, `domblklist "$vm" --inactive --details`. Checkpoints, managed-save state, shared writable disks and external overlays affect whether offline changes are valid. A paused VM still owns its disks. A guest with saved RAM can resume with stale disk state.
3. For disk-level operations, resolve **all** layers and other consumers, including other domains, FUSE/NBD exports and backup/block jobs. Use an offline consistent copy for inspection of a running workload. Never grant a second writer access to a live guest, an in-use base image, or an image opened by another tool. For multi-disk guests inspect a consistent set, in guest device order.
4. In the examples, `$image` is the verified image path, `$fmt` its verified format, guest paths start at `/` **inside** the guest, and output variables are caller-selected host paths. For untrusted input, explicitly select the expected image format and inspect backing references before opening it. Verify free space, permissions and unused output names before creating files. Do not change image ownership or disable locking to make a command pass.
5. Preview changes when supported. Before irreversible actions confirm the exact domain, volumes/layers, data to be lost and recovery source. XML backups preserve configuration only. After changes verify the relevant live and/or persistent state; after interruption inspect actual state and partial outputs before retrying.

For libvirt guest DHCP/DNS use `virsh net-*` and the network daemon's journal. For host-wide dnsmasq, routing and firewall policy, use [network-management](../network-management/SKILL.md).
