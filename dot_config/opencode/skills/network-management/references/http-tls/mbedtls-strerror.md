# mbedtls_strerror — decode a negative TLS library error offline

```sh
mbedtls_strerror -0x2700
```

Pass the signed decimal or hexadecimal code from the application's error, using `mbedtls3_strerror` for a client built against the 3.x library. For the example, the result identifies X.509 verification failure; it does not say whether the cause was trust, revocation or a bad signature.

Use the finer-grained verification flags from the same attempt and the public certificate metadata to narrow it down. Error translation sends no network traffic and needs no secret or session trace.

Local reference: usage from `mbedtls_strerror` and `mbedtls3_strerror`.
