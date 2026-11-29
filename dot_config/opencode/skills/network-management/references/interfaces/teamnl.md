# teamnl — inspect kernel team ports and options

`teamnl "$team" ports` queries the kernel driver, while `teamnl "$team" options` lists options for that device. Use a name returned by the latter with `teamnl "$team" getoption "$option"`. For a per-port value specify `teamnl -p "$port" "$team" getoption "$option"`; a device-wide value and a port-specific value need not coincide.

If `teamnl` sees the member but `teamdctl` does not select it, check the userspace runner/link watcher instead of recreating the kernel device. `setoption` changes kernel state directly and can conflict with teamd or NetworkManager. Use this tool primarily to observe the kernel side of an existing team. `man teamnl`.
