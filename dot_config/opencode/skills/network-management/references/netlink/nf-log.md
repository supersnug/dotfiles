# nf-log

`nf-log` is a consumer for a Netfilter logging group. Its normal startup changes logger bindings, which can conflict with an existing collector. To discover its positional syntax without binding a group:

```sh
nf-log -h
```

This usage path returns status 2. For local inspection of an existing setup, check the configured collector's service status and recent journal, and, if readable, `cat /proc/net/netfilter/nfnetlink_log` for registered group instances. A registered group indicates a binding, not that any rule has logged traffic. Check collector timestamps against the interval in question; a missing proc file does not establish that logging was disabled everywhere.
