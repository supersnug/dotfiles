# virtinterfaced — libvirt's host-interface API

`/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" iface-list --all` queries interfaces visible to this backend. Use `iface-dumpxml "$iface"` to inspect a definition. If the API is unavailable check `virtinterfaced.socket` and `journalctl -b -u virtinterfaced`; support depends on the host interface backend.

For a guest NIC use `domiflist`; for the managed NAT bridge use `net-info`. Do not take down a host interface while diagnosing a disconnected guest. See `man 8 virtinterfaced`.

If a domain interface has `type='bridge'`, obtain its source bridge from domain XML and inspect `ip -d link show dev "$bridge"` and `bridge link show master "$bridge"`. A bridge can exist in the kernel without an interface definition in this backend. If there *is* a definition, compare `iface-dumpxml "$iface"` and `iface-dumpxml "$iface" --inactive` for runtime versus configured settings. Check [virt-admin](virt-admin.md) at `virtinterfaced:///system` for API-level client errors.
