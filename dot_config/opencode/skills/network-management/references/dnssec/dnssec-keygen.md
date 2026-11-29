# dnssec-keygen — create a software DNSSEC key pair

For **manual offline signing**, choose a new private staging directory and an algorithm allowed by the zone's policy. Example for a KSK/ZSK split using algorithm 13:

```sh
(umask 077 && dnssec-keygen -K "$staging_keys" -a ECDSAP256SHA256 -f KSK example.test.)
(umask 077 && dnssec-keygen -K "$staging_keys" -a ECDSAP256SHA256 example.test.)
```

Each prints a basename encoding owner, algorithm and key tag. The `.key` contains a public DNSKEY (typically flags 257 for the KSK and 256 for the ZSK); protect the `.private` file. Record the basename for each role and inspect timing using [dnssec-settime](dnssec-settime.md). Do not rerun on an uncertain outcome before inspecting the directory: each invocation can generate a different key.

Neither key generation nor placement in an arbitrary directory publishes DNSKEY/DS or signs data. For rollover, establish the current signer, timing, parent update and recovery plan before changing an active repository. If named already manages `dnssec-policy`, use its policy workflow rather than introducing a separate manual key pair. See `man dnssec-keygen`.
