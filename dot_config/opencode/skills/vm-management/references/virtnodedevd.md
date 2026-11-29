# virtnodedevd — host device inventory for libvirt

`/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" nodedev-list --cap pci` lists known PCI devices; `nodedev-dumpxml "$node"` identifies its PCI address, driver and available isolation information. Check `journalctl -b -u virtnodedevd` if the API cannot enumerate devices.

Inventory is read-only. Detaching a host controller or GPU for passthrough can disable its host function; inspect the IOMMU group and host use before considering assignment. See `man 8 virtnodedevd`.

Match the domain's `<hostdev><source><address …/></source></hostdev>` against the **source** PCI address in node XML, not the guest-visible address. Set `bdf` to the resulting host `dddd:bb:ss.f` identifier and inspect `readlink -f "/sys/bus/pci/devices/$bdf/driver"` and the `iommu_group/devices/` entries beneath that device. Other group members and services using the host function determine whether assignment is viable. For a missing inventory distinguish a missing sysfs device from an RPC failure at `virtnodedevd:///system` ([virt-admin](virt-admin.md)).
