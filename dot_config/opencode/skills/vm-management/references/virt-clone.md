# virt-clone — duplicate a stopped guest

`virt-install` package, `man virt-clone`. Inspect source disks, XML, NVRAM and snapshots first. A clone is a new domain, not a backup of all snapshot history.

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-clone --connect "$uri" --original "$vm" --name "$clone" \
  --file "$new_disk" --print-xml
```

Supply one unused `--file` per cloned disk and check what is shared or skipped (especially read-only CD-ROMs). Verify firmware variables will be distinct. Run without `--print-xml` to perform the approved copy. Compare both definitions with `virsh domblklist`, `domiflist` and `domuuid` on the same URI. The guest filesystem identity is copied unchanged. Before bringing both online, address conflicting hostnames, machine IDs, credentials or static IPs on the clone; see [virt-sysprep](virt-sysprep.md).

**Check independence before first boot.** Compare `dumpxml --inactive` for both definitions: source/destination paths for writable disks, `<nvram>`, MACs and host device assignments. While offline, inspect the clone's `qemu-img info --backing-chain` for every file disk. An intentional shared read-only base must remain available; a clone intended to survive deletion of the source must not depend on source-owned layers. `--preserve-data` reuses supplied disk contents rather than making a fresh copy. `--skip-copy` is inappropriate for a writable disk that both guests would use.

If copying fails halfway, list domains and volumes and inspect the proposed output paths first. Separate new partial artifacts from pre-existing media or shared backing files before deciding what to remove. Avoid `--replace` as a retry strategy.
