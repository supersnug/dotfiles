# virsh — domains, networks, snapshots and pools

`libvirt`: `/usr/bin/virsh`, `man 1 virsh`. Use `virsh help COMMAND` for this build's arguments. Start with the requested VM on the system connection:

```sh
uri=qemu:///system
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" list --all
# Set vm to the requested name or UUID from this connection.
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" dominfo "$vm"
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" dumpxml --inactive "$vm"
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" domblklist "$vm" --details
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" snapshot-list "$vm" --tree
```

Use the [desktop authentication flow](../authentication.md) for reads and writes. If libvirt reports “read only access prevents …”, keep `pkexec` and the same URI; omit `-r` only for a command that requires a normal connection.

**Lifecycle.** `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c "$uri" start "$vm"` starts a defined guest; `shutdown "$vm"` requests an orderly shutdown. Check `domstate "$vm" --reason`; a successful request does not mean the guest is off. If it stalls, inspect guest console, ACPI/agent availability and the daemon journal. `destroy` is a power cut. `undefine` removes a definition and may also affect saved state, snapshot metadata or NVRAM depending on flags; inventory these before removal. Never append `--remove-all-storage` as routine cleanup.

**Configuration.** For a persistent domain, inspect `dumpxml --inactive` alongside `dumpxml` (live if running). Save the former to a new private file before editing. Use [virt-xml](virt-xml.md) to preview changes; use `define --validate "$xml"` for a reviewed domain definition. `--live` affects a running guest, `--config` its next boot. Verify both views for hotplug changes.

**Virtual networks.**

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" net-list --all
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" domiflist "$vm"
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" net-dumpxml "$net"
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" net-dhcp-leases "$net"
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c "$uri" domifaddr "$vm" --source lease   # running guest; normal connection required
```

An empty lease list is expected for a stopped guest or one using a static address. Match by MAC. For a new persistent network validate its XML (`virt-xml-validate "$xml" network`), check subnet/bridge conflicts, then `net-define "$xml"`, `net-start "$net"` and, only if requested, `net-autostart "$net"`. For a DHCP reservation on an active persistent network, review a `<host mac='…' name='…' ip='…'/>` file against existing leases and network XML; use `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c "$uri" net-update "$net" add-last ip-dhcp-host "$host_xml" --live --config`. Verify active and `net-dumpxml --inactive` XML; a running client may need to renew. `net-destroy` disconnects guests. For failures check `journalctl -b -u virtnetworkd` before changing host services.

**Storage.** `pool-list --all --details`, `pool-dumpxml "$pool"`, `vol-list "$pool" --details` and `vol-path --pool "$pool" "$vol"` map volumes to host paths. `pool-refresh "$pool"` re-enumerates changed directory contents; it does not verify filesystem health. To allocate, choose an unused name and a pool with headroom, then `vol-create-as "$pool" "$vol" 20G --format qcow2` on a compatible file pool. Verify with `vol-info`. Before removing a volume check all domain XML, snapshot/checkpoint metadata and backing chains across pools.

**Snapshots and recovery.** `snapshot-list "$vm" --tree`, `snapshot-current "$vm" --name` and `snapshot-dumpxml "$vm" "$snap"` show metadata; an external snapshot redirects later writes into overlays. Check **each** disk, even removable media, against current XML and [qemu-img](qemu-img.md) chain evidence. `snapshot-delete --metadata` does not merge disk data. A merge, pivot or revert needs a separately reviewed per-disk plan, a recoverable backup and verification of the final active sources. Do not unlink layers to make the tree match metadata.

### VM paused or disk I/O appears stalled

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" domstate "$vm" --reason
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" domblkerror "$vm"
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" domblklist "$vm" --details
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" domjobinfo "$vm"
```

For a running domain use `domblkstat "$vm" "$target" --human` to compare disk activity over time; `blockjob "$vm" "$target" --info` queries that disk's current job. Block statistics are counters, not a filesystem free-space report. For an I/O error, map the reported target to its source, check the backing storage's availability, free space and journal. Correct the backing problem before an authorized `resume`; verify `domstate --reason` and fresh I/O afterwards.

### Back up a running guest without opening its disks in a second tool

For a supported live guest use libvirt's backup API. Read `/usr/share/doc/libvirt/html/kbase/live_full_disk_backup.html`. Inventory writable targets, destination capacity, existing jobs and checkpoints. Prepare a private push-mode backup XML specifying every disk to include or exclude and new absolute destination paths on recovery storage. For example, an included file disk element is `<disk name='TARGET' backup='yes' type='file'><target file='/absolute/new-backup'/></disk>` within `<domainbackup mode='push'><disks>…</disks></domainbackup>`. Substitute actual target names and paths.

Run `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c "$uri" backup-begin "$vm" "$backup_xml"` once the plan is approved. `backup-dumpxml "$vm"` shows the effective configuration **while the job runs**; track `domjobinfo "$vm"` and inspect `domjobinfo "$vm" --completed` for completion statistics if available. A vanished job alone is not success: verify completion and inspect/test the resulting independent backup. Coordinate guest/application quiescing if crash consistency is insufficient. Capture the domain definition and recovery-critical state such as UEFI variables separately at a consistent point. An external overlay on the same storage is not an independent backup.

### Change installer media

Identify the row with `Device=cdrom` in `domblklist --details`; do not assume `sda`. Inspect snapshots for dependencies first. Preview with `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c "$uri" change-media "$vm" "$cd_target" "$iso" --update --print-xml`. For an empty drive choose `--insert`; for a persistent powered-off guest apply with `--config`; for an active persistent guest specify `--live --config` if both views should change. Verify both disk lists. Ejecting a medium does not mean its backing files can be deleted.
