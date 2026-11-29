# rfkill — locate the radio block

`rfkill -o ID,TYPE,DEVICE,SOFT,HARD` lists kernel radio switches. Select the WLAN row for the adapter by type/device; numeric IDs may change after hotplug. `rfkill event` can show transitions while the user operates a switch; stop the observer after reproducing the problem.

A **hard** block needs hardware, firmware or platform action. A **soft** block may be cleared with an authorized `rfkill unblock "$id"` targeting the specific device. Do not unblock all radios to fix Wi-Fi. Re-read the same columns, then `nmcli radio wifi` and `iw dev "$ifname" link`: an unblocked radio can remain disabled in software or simply not associated. Provided by `util-linux`; `man 8 rfkill`.
