# dnssec-verify — verify the complete signed zone offline

```sh
dnssec-verify -o example.test. "$signed_copy"
```

Use the **signed** master file with its exact origin. For a raw-format signed zone add `-I raw`. If validating dynamic data, obtain a consistent signed base plus journal and select the journal with `-J "$journal_copy"` if needed. Do not accidentally check the unsigned input to an inline signer.

This checks RRset coverage per DNSKEY algorithm and completeness of NSEC/NSEC3 denial chains. Read diagnostics for the first failing owner/type and check expiration, signing roles and missing records. Use role-specific switches such as `-x` (DNSKEY signed only by KSKs) only when they accurately reflect the zone's signing policy.

A success says the file is internally signed; it does not contact the parent, prove its DS is current, or verify that secondaries loaded this copy. Compare authoritative SOA/DNSKEY and then validate one positive and one expected negative answer with [delv](delv.md). See `man dnssec-verify`.
