# mbedtls_crl_app — read a CRL with the Mbed TLS parser

`mbedtls_crl_app filename=issuer.crl` parses a local public revocation list. Use `mbedtls3_crl_app` for the Mbed TLS 3 parser. Compare the displayed issuer, update interval and revoked serials with the certificate **from that issuer**. This distinguishes a malformed input file from a client that never loaded it.

Parsing does not authenticate the CRL or install it. If it decodes but the decision differs between applications, check the configured revocation source, current time, signature and freshness. For an NSS database's view, use [crlutil](crlutil.md).

Local reference: `mbedtls_crl_app help`, `mbedtls3_crl_app help`.
