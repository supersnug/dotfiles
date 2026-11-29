# dnssec-ksr — plan the online ZSK/offline KSK handoff

This coordinates pre-signed key RRsets when the online authoritative server cannot access the KSK. The online side needs ZSKs covering the serving window; the offline side needs the matching KSK policy and keys. Pin the zone, policy definitions, explicit UTC start/end dates, and expected rollover times before exchanging files.

During approved provisioning in dedicated working directories:

```sh
dnssec-ksr -K "$zsk_dir" -k "$policy" -l "$online_conf" -i "$start" -e "$end" keygen example.test.
dnssec-ksr -K "$zsk_dir" -k "$policy" -l "$online_conf" -i "$start" -e "$end" request example.test. > request.ksr
```

`keygen` writes keys; `request` emits the scheduled public ZSK bundles. Use new output filenames. Transfer the authenticated **request**, not private ZSK files, to the offline signer. On that system, with its policy and existing scheduled KSKs, the corresponding operation is:

```sh
dnssec-ksr -K "$ksk_dir" -k "$offline_policy" -l "$offline_conf" \
  -i "$start" -e "$end" -f request.ksr sign example.test. > response.skr
```

Verify exit status before using redirected output. Check zone, algorithms, key tags, each bundle's dates and signature coverage including the final interval. Return only the signed response to the online side for BIND's approved SKR import workflow. The response has a finite horizon: schedule its replacement before coverage ends and verify the live DNSKEY/signatures through a validator. See `man dnssec-ksr`, `man rndc` (`skr`).
