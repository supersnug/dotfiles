# mdig — pipeline a small comparison on one DNS server

```sh
mdig @"$server" +tcp -t A service.example.test. -t AAAA service.example.test.
```

Supply the server explicitly: `mdig` does not select it from `resolv.conf`. Place global transport/display options before the first question; per-query options such as `-t` precede the name they apply to. Both questions can be outstanding at once. Match responses by **question name and type**, not by line order.

This is useful when comparing families over the same TCP connection. If a reply is absent or a timeout occurs, repeat that question individually with [dig](dig.md) to distinguish a missing reply from an empty RRset. Avoid large lists while diagnosing a shared resolver. See `man mdig`.
