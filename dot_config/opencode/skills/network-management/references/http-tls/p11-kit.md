# p11-kit — identify the provider behind a TLS token

```sh
p11-kit list-modules
p11-kit list-tokens --only-uris 'pkcs11:'
```

Run as the client user. Module names/paths identify the configured PKCS#11 providers; token URIs identify slots exposing a token. Determine whether the application expects a hardware client identity or the p11-kit **trust** module (server CA policy). A missing provider and an empty token are different failures. Names and serials may identify devices; omit them from shared logs.

If a token is listed but a TLS application cannot use its identity, check whether that application loads the same provider and can see the hardware in its session/container. Enumeration alone tests neither signing nor remote acceptance. For server trust questions, use [trust](trust.md); for GnuTLS certificate visibility, use [p11tool](p11tool.md).

Local reference: `p11-kit(8)`.
