# dpll — inspect hardware clock lock and input pins

```sh
dpll device show
dpll pin show
dpll device show id 0
```

Use the actual numeric device ID for a focused query. A digital phase-locked loop can discipline a NIC clock from external or internal inputs. Match `clock-id`, driver/module and device type before comparing lock status; `holdover` means the clock is continuing without a current valid reference, unlike a normal locked input. Inspect related pins and their connection states before blaming IP reachability for a timing alarm.

`dpll -t monitor` reports subsequent clock/pin notifications with timestamps; Ctrl-C ends it. No exposed timing devices is a normal outcome for many NICs. This tool does not measure the operating system's NTP offset. Source: `man dpll`.
