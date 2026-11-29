# virt-manager — identify the connection used by the desktop frontend

The `virt-manager` package supplies `/usr/bin/virt-manager` and the GSettings schema `org.virt-manager.virt-manager`. A saved graphical connection can differ from `virsh`'s implicit URI. To inspect guests from the CLI, use `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c qemu:///system list --all` rather than requiring a display.

For a graphical console the user can open virt-manager in their desktop session if that frontend has authorized system access. A shut-off guest has no live display. Do not elevate the whole GUI or assume a privileged CLI command grants the GUI access; perform management via the [authenticated CLI](../authentication.md). See `man virt-manager`.
