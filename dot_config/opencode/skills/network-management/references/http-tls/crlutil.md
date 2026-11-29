# crlutil — distinguish a CRL on disk from one installed in NSS

```sh
crlutil -S -i issuer.crl
crlutil -L -d sql:/path/to/existing-nssdb
```

`-S` displays an existing CRL file without a database; `-L` lists CRLs held by that particular database. Compare issuer and update times, then the certificate's serial within the **correct issuer's** list. If a CRL is expired, absence of a serial in it cannot establish a current result. A readable CRL does not prove signature validation or that the application uses it.

When the report and client disagree, check database selection, clock, freshness and whether the application uses OCSP instead. Use [ocsptool](ocsptool.md) for an existing OCSP response. Importing or deleting a CRL changes revocation policy; it is not part of this comparison.

Local reference: `crlutil(1)`, `crlutil -H`.
