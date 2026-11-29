# mbedtls_cert_app — parse a public certificate in the application's TLS stack

```sh
mbedtls_cert_app mode=file filename=leaf.pem
```

`mode=file` works on the supplied public certificate. Inspect issuer, subject, validity and reported extensions; compare with [openssl x509](openssl.md) when a file parses in one implementation but not another. For software using Mbed TLS 3, repeat with `mbedtls3_cert_app` to match its parser.

A filesystem/PEM error occurs before network or TLS policy enters the picture. Successful parsing alone does not check that the live endpoint sends this certificate, matches the requested hostname or chains to the client's anchors. Use [mbedtls_ssl_client2](mbedtls-ssl-client2.md) for a validating live test when authorized.

Local reference: `mbedtls_cert_app help`, `mbedtls3_cert_app help`.
