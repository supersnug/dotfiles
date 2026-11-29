# named-journalprint — inspect dynamic-zone transactions

```sh
named-journalprint "$journal_copy" | less
```

Use a consistent offline copy. The binary `.jnl` holds deltas; `add` and `del` lines describe transactions, including SOA transitions. A deleted old SOA followed by an added new SOA normally brackets a serial change, not deletion of the zone. Look for the affected owner and type in context.

This is neither a complete current zone nor a perpetual audit log. Compare the base-plus-journal view using `named-checkzone -j` and the server's current SOA. Do not delete a journal to fix a mismatch. `-c` compacts, and `-u`/`-d` convert the journal; omit them for inspection. See `man named-journalprint`.
