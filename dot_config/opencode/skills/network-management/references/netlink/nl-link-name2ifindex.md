# nl-link-name2ifindex

Ask the current namespace for the numeric interface index of a named link:

```sh
nl-link-name2ifindex lo
```

Compare the integer with the leading index in `ip -o link show dev lo`. This is useful when another diagnostic reports an output interface only by number. Look up the value again after a namespace change or interface recreation; an index is not a persistent device identifier.
