# virtnetworkd — libvirt virtual networks

For a guest that fails to start because its network is missing, run `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" net-list --all` and `net-dumpxml "$net"` before inspecting `journalctl -b -u virtnetworkd`. Check `systemctl status virtnetworkd.socket` on a modular system.

### Trace one guest NIC

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" domiflist "$vm"
# For a NIC of type "network", take net from Source, mac from MAC.
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" net-info "$net"
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" net-dumpxml "$net"
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" net-dhcp-leases "$net" --mac "$mac"
```

If the network is defined but inactive, review its bridge name, forward mode and subnet for conflicts before a requested `net-start`. If active with no lease, check that the XML actually contains a DHCP range and that the guest sent a DHCP request. A static-address guest or externally bridged NIC may never acquire a libvirt lease. For a running guest with a configured agent use `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c "$uri" domifaddr "$vm" --source agent` to compare its view; this query rejects `-r`. Lease presence alone does not confirm guest DNS or connectivity.

Read generated dnsmasq configuration for diagnosis; change managed DNS/DHCP through libvirt, not the generated files. If even read-only `net-*` requests hang, use [virt-admin](virt-admin.md) on `virtnetworkd:///system`. See `man 8 virtnetworkd`.
