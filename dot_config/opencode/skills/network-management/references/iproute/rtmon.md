# rtmon — understand a routing-event recording

`rtmon` records binary RTnetlink messages to a file, starting with a snapshot and then changes to links, addresses or routes. Its `file` argument is an output destination, **not** an existing trace to open.

```sh
rtmon help
ip -ts monitor file /path/to/existing-rtmon.log
```

In a recording, distinguish the initial objects from subsequent deletions or replacements. Compare the device and route prefix across events. Recording begins in the caller's network namespace and cannot reconstruct an event that preceded its initial snapshot. For live observation without writing a trace, use `ip -ts monitor link address route` and stop with Ctrl-C. `man rtmon`; `man ip-monitor`.
