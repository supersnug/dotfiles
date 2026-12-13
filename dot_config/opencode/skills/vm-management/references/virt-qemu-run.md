# virt-qemu-run — run an isolated guest from domain XML

Use this experimental embedded QEMU driver only when a standalone guest is the goal. It does not register the guest on `qemu:///system`. For a normal managed guest use [virt-install](virt-install.md) or [virsh](virsh.md).

For a disposable test, validate the XML with `virt-xml-validate "$test_xml" domain`. Inspect its referenced paths: every writable image, backing dependency, firmware variable store and attached device must be appropriate for this independent instance. A separate state directory does **not** isolate a shared disk. Select a fresh user-owned directory and run `virt-qemu-run --root="$state_dir" "$test_xml"` as the intended unprivileged user.

The command stays in the foreground until guest shutdown. Shut down **inside the guest**; interrupting the launcher terminates QEMU abruptly. A clean exit after guest shutdown, rather than an entry in `virsh list`, is the completion check. With explicit `--root` the caller owns the remaining state directory. See `man virt-qemu-run`.
