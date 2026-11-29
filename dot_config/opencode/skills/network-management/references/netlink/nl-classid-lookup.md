# nl-classid-lookup

Resolve traffic-control handle names using `/etc/libnl/classid`. The shipped table defines `root`; these lookups need no interface:

```sh
nl-classid-lookup --raw root
nl-classid-lookup --reverse ffff:ffff
```

The first form shows the packed numeric ID; the reverse form looks up its name. The mapping is a userspace convenience: a named class need not exist on any device. To check an actual attachment, compare the handle with `nl-class-list` or `nl-qdisc-list` for that device. See `man 8 nl-classid-lookup`.
