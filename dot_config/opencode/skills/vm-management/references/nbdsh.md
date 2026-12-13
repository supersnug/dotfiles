# nbdsh — query an export through the libnbd Python handle

Use `-u` to connect once and repeated `-c` options to ask questions on the same handle `h`:

```sh
nbdsh -u "$nbd_uri" -c 'print(h.get_size())' -c 'print(h.is_read_only())'
```

The first result is bytes; the second is the server's advertised read-only status. This is useful when opening a second connection would consume a one-shot export. These calls are queries, but `nbdsh` is a general Python interpreter with write-capable APIs. Use a read-only server export for inspection and use only your own statements, not commands derived from disk contents. See `man nbdsh`.
