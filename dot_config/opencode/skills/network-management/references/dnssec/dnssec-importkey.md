# dnssec-importkey — schedule publication of an external public DNSKEY

When the actual private key remains with an offline signer, a manual BIND signing workflow can manage publication using a public record and a metadata companion:

```sh
dnssec-importkey -K "$new_staging_dir" -f "$public_dnskey_file" example.test.
```

Use a reviewed DNSKEY file with the correct zone owner. Inspect the staged `.key` against the external signer's authenticated public record and review its dates with `dnssec-settime -p all`. The generated `.private` companion in this case carries metadata, **not signing material**. It cannot create RRSIGs; arrange for the actual signer to supply the required signatures.

Under `dnssec-policy`, BIND's manual specifically advises publishing a nonsigning external DNSKEY as zone data and keeping such files out of the configured key directory. Do not treat this as a way to recover a missing private key. See `man dnssec-importkey`.
