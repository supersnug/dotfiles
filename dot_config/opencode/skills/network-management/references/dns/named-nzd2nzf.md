# named-nzd2nzf — read runtime-added zone declarations

```sh
named-nzd2nzf "$nzd_copy" | less
```

Use a consistent copy of the relevant view's NZD database to inspect zones introduced through `rndc addzone`. Output is NZF-format configuration text, not resource records. A `file` statement points to the master data; inspect that file separately using the matching zone origin.

A zone absent here may be declared statically or in another view. Compare against `named-checkconf -l "$conf"` and authorized `rndc zonestatus` results. A conversion to stdout does not change the running daemon or prove the referenced file exists. See `man named-nzd2nzf`.
