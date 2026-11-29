# dnssec-dsfromkey — compare the actual DS digest

```sh
dnssec-dsfromkey -a SHA-256 "$public_key_file"
dig @"$parent" example.test. DS +norecurse +dnssec
```

Use the child's public `.key` with the correct absolute owner. Compare owner, key tag, key algorithm, digest type and **entire digest**. Type 2 denotes SHA-256; if the parent uses another supported digest, explicitly compute that type. An old and new DS may legitimately coexist during rollover.

To derive candidates from a reviewed file of DNSKEY records, use `dnssec-dsfromkey -a SHA-256 -f "$dnskey_rrset" example.test.`. File mode normally selects KSK-flagged keys; `-A` widens selection to ZSKs, and revoked keys are excluded. `-C` emits child-side CDS, not parent DS. Calculating a match does not authenticate the source file, publish anything, or verify the rest of the chain. Follow up with [delv](delv.md). See `man dnssec-dsfromkey`.
