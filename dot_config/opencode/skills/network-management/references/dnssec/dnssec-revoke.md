# dnssec-revoke — preview the revoked key tag

```sh
dnssec-revoke -R "$key_basename"
```

Uppercase `-R` prints the key tag that the REVOKE-bit version would have **without revoking the key**. Compare that tag with the planned repository names; a modified flag changes the key identity used in signatures. This preview does not test whether a resolver has accepted the key as a managed trust anchor.

The ordinary invocation writes a new revoked key pair. Lowercase `-r` can remove the original pair, while `-f` can overwrite files. These do not belong in a diagnostic run. RFC 5011 trust-anchor revocation requires correctly signed, published evidence and resolver timing; it is not a shortcut for ordinary ZSK retirement, DS replacement, or deleting a leaked secret. Verify the replacement chain and parent/anchor state through the relevant rollover procedure. See `man dnssec-revoke`.
