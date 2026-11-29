# DNSSEC: distinguish the zone, delegation and validator

First establish whether the failure is in one validating resolver, the signed zone itself, or the parent-to-child handoff. Use the intended resolver/view, especially for private names. In the examples `example.test.` stands for **your zone**, and `$resolver`, `$parent` and `$child` are appropriate resolver/authority addresses, not suggested public targets.

1. Query the affected RRset with [delv](delv.md) for independent validation. Compare system time to RRSIG inception and expiration. An authenticated insecure delegation is different from a signed branch that fails validation.
2. Inspect `dig @"$parent" example.test. DS +dnssec +norecurse` **on the parent**, and `dig @"$child" example.test. DNSKEY +dnssec +norecurse` **on the child**. Verify the authority and view of each reply; compare digest, key algorithm and tag using [dnssec-dsfromkey](dnssec-dsfromkey.md). A tag alone is not identity.
3. For a zone you operate, use [dnssec-verify](dnssec-verify.md) on a consistent signed copy. Compare serials, signatures and DNSKEYs across authorities; allow for record TTLs when comparing recursive caches. A sound local zone can still be unreachable through an obsolete parent DS.

| Work on | Utility |
|---|---|
| Local validation through a recursive server | [delv](delv.md) |
| DS digest from DNSKEY; authenticate child rollover signals | [dnssec-dsfromkey](dnssec-dsfromkey.md), [dnssec-cds](dnssec-cds.md) |
| Generate a key pair, reference an HSM key, or stage an external public key | [dnssec-keygen](dnssec-keygen.md), [dnssec-keyfromlabel](dnssec-keyfromlabel.md), [dnssec-importkey](dnssec-importkey.md) |
| Inspect key timings or preview an RFC 5011 revocation tag | [dnssec-settime](dnssec-settime.md), [dnssec-revoke](dnssec-revoke.md) |
| Offline KSK workflow (`keygen`, `request`, `sign` modes) | [dnssec-ksr](dnssec-ksr.md) |
| Manually sign a candidate; verify signed data | [dnssec-signzone](dnssec-signzone.md), [dnssec-verify](dnssec-verify.md) |
| Check one NSEC3 owner calculation | [nsec3hash](nsec3hash.md) |

Discover the signing owner before acting. BIND `dnssec-policy` can manage keys and signatures automatically; manual file generation, timing edits and an independent signer can conflict with it. Keep staging writes outside active key and zone directories. DNSSEC authenticates DNS data; [TSIG](../dns/tsig-keygen.md) authenticates transactions between peers.
