# nbdfuse — expose a block export as a read-only local file

Choose an empty, user-owned mount directory and a verified export. Run `nbdfuse -r "$mountdir" "$nbd_uri"` as the current user. While it is serving, check from a second terminal:

```sh
findmnt -M "$mountdir"
stat -c '%s bytes' -- "$mountdir/nbd"
```

The default entry `nbd` represents the whole logical disk. It is not a directory tree of guest files; `-r` prevents writes through this mount. Compare its apparent size with the selected export. Close readers, run `fusermount3 -u "$mountdir"` as the mounting user, then check that `findmnt -M "$mountdir"` no longer reports a mount and the client has exited. See `man nbdfuse`.
