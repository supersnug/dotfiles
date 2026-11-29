# delv — validate an answer locally

```sh
delv @"$resolver" service.example.test. A
delv @"$resolver" service.example.test. A +rtrace +vtrace
```

In the default forwarding mode, give `delv` a recursive server that can return the target RRset, DNSKEY, DS and denial records. The second command reports fetches and validator decisions; follow the first broken link rather than treating every resulting validation error as independent. `dig +dnssec` requests signature data; `delv` actually checks it using a trust anchor.

“Fully validated” means the data chains to the selected anchor. An unsigned answer can be legitimate where there is authenticated proof of no DS. A broken trust chain, an expired signature or missing required keys warrants checking the authoritative evidence and UTC time. A transport failure or an upstream that withholds DNSSEC records can also prevent a conclusion.

For a private signed island, use its independently trusted BIND-format anchor and exact name: `delv -a "$anchor_file" +root=example.test. @"$resolver" service.example.test. A`. Do not bootstrap trust from the failing reply itself. `delv` does not use a running named's managed-keys database; a discrepancy can be due to anchors as well as data. Verify the original client path separately. See `man delv`.
