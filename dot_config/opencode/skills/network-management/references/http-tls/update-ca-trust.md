# update-ca-trust — distinguish policy inputs from generated CA bundles

On this distribution, site policy belongs under `/etc/ca-certificates/trust-source/`, with `anchors/` for CAs to trust and `blocklist/` for distrust. Packaged inputs live under `/usr/share/ca-certificates/trust-source/`. Files in `/etc/ca-certificates/extracted/` are generated; editing a generated PEM file is temporary.

To compare what the current inputs would generate without updating the system store, choose a new private directory:

```sh
out=$(mktemp -d) && update-ca-trust extract -o "$out"
```

On success inspect `$out/tls-ca-bundle.pem` using an offline chain verification. This writes only an extracted copy of the policy; it does not repair a missing intermediate, hostname mismatch or expired certificate.

For an independently approved system-wide CA change, first identify and preserve the previous **source** entry, confirm the CA fingerprint and scope, then update the source and run `update-ca-trust extract` through the host's privilege procedure. Retest from the failing application (some cache trust). To roll back, restore the previous source and regenerate; do not restore one generated file while leaving other formats inconsistent.

Local reference: `update-ca-trust(8)` from `ca-certificates-utils`.
