# virt-xml-validate — check an XML document against local schemas

`libvirt` installs the command and `/usr/share/libvirt/schemas/`. Validate a saved candidate before defining it:

```sh
virt-xml-validate "$domain_xml" domain
virt-xml-validate "$network_xml" network
```

Zero exit means the document matched the selected schema. It does not prove paths are accessible, firmware exists or the guest boots. Follow with a review against the host's domain capabilities or network inventory. See `man virt-xml-validate`.
