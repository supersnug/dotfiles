# dnssec-signzone — sign a staged primary zone

Only for a zone assigned to manual signing. Use a private scratch working directory containing a reviewed unsigned input, a dedicated key directory with **only the intended zone's keys**, and fresh output names. The signer can create auxiliary files in the current directory as well as the signed output.

```sh
named-checkzone example.test. zone.unsigned
dnssec-signzone -S -K ./keys -o example.test. -a -f zone.candidate.signed zone.unsigned
dnssec-verify -o example.test. zone.candidate.signed
```

Proceed only when the previous command succeeds. `-S` consults key timing metadata for publication and signing; `-a` checks generated signatures. Confirm the KSK/ZSK roles and activation times first. Needed keys missing from the signed output or wrong owner/origin are input problems, not reasons to disable checks. Inspect the SOA serial explicitly: signature generation does not guarantee secondaries will transfer a version with an unchanged serial.

Review validity windows against clock and re-signing schedule, and check denial chains with [dnssec-verify](dnssec-verify.md). Compare the published DNSKEY candidate to the parent's DS before deployment. Do not sign over the live unsigned source, a dynamic journal, or inline-signing output. After an approved deployment, compare serials/keys on every intended authority and validate from the affected resolver path. See `man dnssec-signzone`.
