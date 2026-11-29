# nf-ct-events

Shows new, updated and deleted conntrack objects as local Netfilter notifications arrive. It also subscribes to expectation groups. This executable ignores arguments: **`--help` starts the listener**.

For a short observation in an authorized network namespace:

```sh
timeout 5s nf-ct-events
```

Exit status 124 is expected if `timeout` ends the watch. A permission error means the subscription failed. An idle interval says nothing about entries that already existed. `ENOBUFS` means notifications were lost: use [nf-ct-list](nf-ct-list.md) for current state rather than reconstructing it from an incomplete stream. Treat printed tuples as local diagnostic data.
