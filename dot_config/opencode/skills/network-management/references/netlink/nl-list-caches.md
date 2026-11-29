# nl-list-caches

Inspect the cache implementations registered in this libnl process:

```sh
nl-list-caches | less
```

Look for the object type and the supported operations, such as message parsing or dump formats. These records describe the library's ability to represent objects; they are not a dump of cached host addresses, neighbours or connections. For current neighbour entries run [nl-neigh-list](nl-neigh-list.md); for Generic Netlink families registered in the kernel run [genl-ctrl-list](genl-ctrl-list.md).
