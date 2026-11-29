# nl-link-list

Display kernel link objects, including their interface indices, MTUs and flags:

```sh
nl-link-list --name=lo --details
```

Use `--stats` to include per-link counters. On a physical interface, administrative `UP` alone does not prove carrier, a usable IP address or a working route. Check the lower-layer state, then use [nl-addr-list](nl-addr-list.md) for assigned addresses. A successful listing with no match calls for checking the name and network namespace.
