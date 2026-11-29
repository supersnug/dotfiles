# trust — check shared CA policy for server authentication

```sh
trust list --filter=ca-anchors --purpose=server-auth
trust list --filter=blocklist
```

The first result selects anchors usable for TLS server authentication; the second shows explicit distrust. Compare the expected CA using the actual public certificate, not just its subject/label: two certificates can share a name. To test a bundle, `trust extract --filter=ca-anchors --purpose=server-auth --format=pem-bundle ./test-anchors.pem` creates a local file; use a new path. Verify the leaf, name and intermediates separately with [openssl](openssl.md).

An anchor in p11-kit does not establish that the failing process uses this store. Check the client backend and its overrides, container filesystem, and any NSS database. A positive-only PEM bundle cannot express the full shared distrust policy. Avoid adding the failing leaf certificate as a general-purpose CA.

Local reference: `trust(1)` from `p11-kit`.
