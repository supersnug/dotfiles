# virtqemud — system QEMU driver

Inspect `systemctl status virtqemud.socket virtqemud.service` and `journalctl -b -u virtqemud`. Socket activation means an idle service can be stopped while its socket is healthy. Test the client path with `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c qemu:///system list --all`; admin operations use `virtqemud:///system`.

For a domain startup failure also inspect its own QEMU log (system guests normally under `/var/log/libvirt/qemu/`) and verify disk, NVRAM and firmware paths. Do not launch `/usr/bin/virtqemud` alongside systemd's instance. See `man 8 virtqemud`.

| Where it fails | Next check |
|---|---|
| `list --all` cannot open the system socket | `systemctl status virtqemud.socket virtqemud-ro.socket`; compare the exact pathname and credentials in the error. |
| Domain definition exists, but QEMU never starts | `dumpxml --inactive "$vm"`; compare machine/firmware to `domcapabilities`, check active pool/network and permissions on every source. Look for the first driver error in the launch time window. |
| QEMU starts, then firmware cannot boot | Check selected boot device, disk bus and writable NVRAM, then the guest console. Reaching firmware already demonstrates a working driver connection. |
| All domain API requests queue up | Use [virt-admin](virt-admin.md) on `virtqemud:///system` to compare worker availability and queue depth with storage/network daemon health. |
