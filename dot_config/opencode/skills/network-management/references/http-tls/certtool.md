# certtool — inspect and verify public certificates with GnuTLS

```sh
certtool --certificate-info --infile leaf.pem
certtool --verify --infile served-chain.pem --load-ca-certificate approved-roots.pem \
  --verify-hostname web.example.net --verify-purpose 1.3.6.1.5.5.7.3.1
```

Use a public PEM leaf and a PEM chain ordered leaf first, then the applicable intermediates. Inspect issuer, SAN DNS names, validity dates and extended key usage. The purpose OID above is TLS server authentication. A valid parse establishes only file format; look at the verification result and exit status of the second command.

Obtain the root bundle independently. A `--verify-chain` test that treats the chain's own final certificate as an anchor answers a different question than verifying against an approved trust set. If only the live service fails, compare the saved intermediates and SNI-selected leaf with the certificates the server actually supplies.

Local reference: `certtool(1)`.
