# nf-monitor

Subscribe to selected conntrack multicast groups for local lifecycle notifications. Discover group names with `nf-monitor -h` (usage exits 2). For an authorized observation of expiring or removed entries:

```sh
timeout 5s nf-monitor ct-destroy
```

Specify a group: invoking it with none does not subscribe to all groups. A destroy event concerns tracked state, not necessarily an application closing at that moment. No output before the timeout can simply mean there were no matching events. Distinguish that from an error joining the group. Use [nf-ct-list](nf-ct-list.md) for a snapshot.
