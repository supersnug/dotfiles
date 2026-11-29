# virt-qemu-qmp-proxy — query a running guest through QMP

Use `virsh` first. For a specific diagnostic that needs a QMP client, `/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-qemu-qmp-proxy -c "$uri" "$vm" "$private_dir/qmp.sock"` exposes a local Unix socket. The directory must be private and the path unused. **Even querying through this proxy taints the running guest**; confirm that is acceptable.

Keep queries read-only. Direct state changes can desynchronize libvirt from QEMU. Interrupt the proxy when done; verify the guest is still running via `virsh`. `man virt-qemu-qmp-proxy` documents the taint and lifecycle.
