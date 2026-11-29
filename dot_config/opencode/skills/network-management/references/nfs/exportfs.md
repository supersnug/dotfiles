# exportfs — reconcile server export rules

Read active rules with `/usr/bin/pkexec --disable-internal-agent /usr/bin/exportfs -s`. Compare the specific path, allowed client, `ro`/`rw`, squash and `sec=` options to `/etc/exports` and `/etc/exports.d/*.exports`. There must be no whitespace between a client specification and its parenthesized options.

After a reviewed change to those files:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/exportfs -rv
/usr/bin/pkexec --disable-internal-agent /usr/bin/exportfs -s
```

Re-export reconciles the **whole** table, including removal of deleted rules. Check all pending edits first. Verify the intended client's access to one known file as its normal user. If a rule was wrong, restore the reviewed declaration and reconcile again. See `exports(5)` and `exportfs(8)`.
