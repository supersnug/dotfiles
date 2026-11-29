# nl-link-ifindex2name

Translate an interface index from a local diagnostic into its current link name. For a namespace-local round trip:

```sh
idx=$(nl-link-name2ifindex lo) && nl-link-ifindex2name "$idx"
```

The second command should return `lo`. For an index from an event, use the namespace where the event was observed. A name lookup can fail after deletion; a reused index can now resolve to another interface. Check the timestamp and `ip -o link show` before treating a historical match as current.
