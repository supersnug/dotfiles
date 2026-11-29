# devlink — map driver devices to ports and health reports

```sh
devlink dev show
devlink port show
devlink dev info pci/0000:01:00.0
devlink health show
```

Use a bus/device identifier from the first command in place of the example PCI address. Port output can associate a netdev with a device/port index and flavour (e.g. physical or PCI virtual function). Firmware `running` and `stored` version groups can differ. Health reporters are driver-defined; compare the named reporter's state and error/recovery counts with the time of the symptom.

An empty device or reporter list can simply mean the driver doesn't implement that part of devlink. A permission error is a different result; if needed for an authorized read use e.g. `/usr/bin/pkexec --disable-internal-agent /usr/bin/devlink health show`. Reload, recovery, flash and self-test operations can interrupt traffic; none are needed to read these reports. `man devlink-dev`, `man devlink-port`, `man devlink-health`.
