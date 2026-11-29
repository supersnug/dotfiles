# virt-xml — review a targeted XML change

`virt-install` package, `man virt-xml`. Operates on one XML action and option group per invocation. For a persistent guest CPU change:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-xml --connect "$uri" "$vm" --edit --vcpus 4 --print-diff
```

Read the diff against the current inactive XML, including topology and maximum CPU count. To save an approved edit omit `--print-diff`; check `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" dumpxml --inactive "$vm"`. A persistent edit may require a full stop/start. `--update` is a separate live operation subject to device support. For NIC/disk edits select the existing device explicitly, e.g. `--edit target=vda`; never rely on “first disk” on a multi-disk guest.

**Replace an offline disk with a verified copy.** Set `target` from `domblklist --inactive --details`. Verify that the replacement can boot with the same controller and has the **same** image format for this example. Save the inactive XML to a new private file. Preview:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-xml --connect "$uri" "$vm" --edit "target=$target" \
  --disk "path=$new_disk" --print-diff
```

Check that only the intended source changes and that bus, target, readonly state and boot order remain correct. Re-run the reviewed command without `--print-diff` to define the edit, then repeat `domblklist --inactive --details`. If the image format changes, review the resulting driver format explicitly. Restore a saved definition with `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c "$uri" define --validate "$saved_xml"` only after checking that any changes made since the save are also accounted for; redefining XML does not roll back disk contents.
