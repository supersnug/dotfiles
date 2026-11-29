# qemu-system-x86_64 — check x86 emulator capabilities

`qemu-system-x86` supplies this emulator. Query this build with `qemu-system-x86_64 -machine help`, `-accel help` or `-device help`. Compare supported machine types with `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c "$uri" domcapabilities`; this query requires the normal connection even though it only returns capabilities. A listed accelerator is not proof it is usable by the daemon's account.

For an existing persistent guest, get its `<type arch=… machine=…>`, `<emulator>`, `<loader>` and `<nvram>` from `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" dumpxml --inactive "$vm"`. Set `machine` from that definition and ask `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c "$uri" domcapabilities --virttype kvm --arch x86_64 --machine "$machine"` about **that** machine. Check the firmware descriptor and executable if a package upgrade makes a formerly working definition fail. Changing a versioned machine type or regenerating NVRAM can change the guest-visible hardware or boot entries.

Let libvirt manage the command line, locks and display. Starting a second emulator with the same disk does not reproduce the original service credentials or device setup. `man qemu-system-x86_64` points to the QEMU manual.
