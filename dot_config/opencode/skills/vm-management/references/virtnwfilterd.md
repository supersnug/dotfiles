# virtnwfilterd — libvirt guest NIC filters

Use `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" nwfilter-list` and `nwfilter-dumpxml "$filter"` to inspect a filter. Look for a matching `<filterref>` on the domain interface before attributing dropped packets to it. `journalctl -b -u virtnwfilterd` covers driver errors.

Filters may be reused by several guests. Inventory those references before changing a definition. This is distinct from the NAT network and host-wide firewalld configuration. See `man 8 virtnwfilterd`.

For a running guest map `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" domiflist "$vm"` to its host tap name. `nwfilter-binding-list` shows active port bindings; `nwfilter-binding-dumpxml "$tap"` identifies that port's filter and parameters. Follow nested `<filterref>` entries with `nwfilter-dumpxml` to see the actual rule definitions. A stopped guest may have a persistent `<filterref>` but no runtime binding. For a blocked filter API request use [virt-admin](virt-admin.md) on `virtnwfilterd:///system`.
