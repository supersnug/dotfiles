# dnssec-settime — read the key schedule before changing it

```sh
dnssec-settime -p all "$key_basename"
dnssec-settime -u -p A "$key_basename"
```

The first prints the key's stored schedule; the second prints activation in epoch seconds for comparison. Use the matching key pair accessible to its owner. Publication adds the public DNSKEY, activation allows signing, inactivation stops new signing while the key can remain published, and deletion removes it from the published set. A recorded DS date is metadata, not a parent query.

Compare dates to the signer's current clock, published DNSKEY/RRSIG key tags, cache TTLs, and actual parent DS. An unset date is not proof of a missed live rollover. Lowercase `-p` **prints**; uppercase `-P`, `-A`, `-I`, `-D` and related setters modify key files. Do not hand-adjust policy-managed keys or artificial key-state switches to make a status report look current. See `man dnssec-settime`.
