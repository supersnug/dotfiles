# named-checkconf — validate the effective include tree

```sh
named-checkconf "$conf"
named-checkconf -l "$conf"
named-checkconf -z "$conf"
```

The first parses configuration and included files; silence and status zero mean the check passed. `-l` lists configured zones with class, view and type. `-z` goes further by test-loading primary zones, so run it against trusted configuration with the corresponding data tree accessible. For a chrooted instance use a matching `-t` context as permitted, rather than rewriting all its absolute paths.

If a directive seems to be missing, `named-checkconf -p -x "$conf"` prints canonical configuration while obscuring shared secrets. Paths, domains and policy remain sensitive. Check the first reported file/line; a “permission denied” from a user check is not a syntax error. A pass does not test socket availability, daemon-user permissions, separate `rndc.key` parsing, upstreams, or the running instance. Compare `[view, zone]` and serial via [rndc](rndc.md). See `man named-checkconf`.
