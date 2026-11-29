# showmount — ask a known server for its advertised exports

For a server expected to offer the v3 MOUNT service, run this from the affected client:

```sh
showmount -e files.example.org
```

Compare the requested path with the advertised export list. Appearance is not a grant of access to the caller; test an allowed mount and read separately. A v4-only server can work perfectly and never answer this request. For v4 use its published namespace and the server's [active export table](exportfs.md). Mount records can be stale and are not a reliable client count. See `showmount(8)`.
