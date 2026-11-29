# p11tool — inspect public certificates visible to GnuTLS

```sh
p11tool --list-token-urls
p11tool --only-urls --list-all-certs 'pkcs11:token=Example'
```

Substitute the exact URI returned by the first command, quoted as one argument. The second asks for certificate objects, without login or private-key export. Some tokens hide certificates before login; an empty list alone does not mean the object was deleted.

If only a 32-bit program fails, the packaged `p11tool-32` is the corresponding frontend for the 32-bit PKCS#11 stack. Compare token visibility under the same account. A difference suggests a provider/module architecture or path mismatch. Neither listing proves the server trusts a client certificate or that signing is available.

Local reference: `p11tool(1)`, `p11tool --help`; packages `gnutls`, `lib32-gnutls`.
