# named-checkzone — test the data BIND would load

```sh
named-checkzone example.test. "$zonefile"
```

Supply the actual zone apex, not the filename or the affected host. Read the reported owner, diagnostics, loaded SOA serial and final `OK`. Unexpected owner names often come from a missing trailing dot or the wrong origin. For relative `$INCLUDE` paths use the server's working directory (`-w "$zone_dir"`). Resolve warnings about out-of-zone data or missing address records in context instead of suppressing checks.

For a **consistent offline copy** of a dynamic zone and its journal, add `-j`, or use `-J "$journal"` for a named journal. Without that, a good result describes only the base file. Raw master files need `-f raw`. Compare the checked serial with an authoritative SOA query; a successful parse cannot verify publication or parent delegation. For conversion see [named-compilezone](named-compilezone.md). See `man named-checkzone`.
