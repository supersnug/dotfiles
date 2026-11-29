# openssl — authenticate a TLS endpoint and inspect its chain

For a known service behind a name-based virtual host, keep **three inputs** distinct: TCP destination, SNI for selecting the service, and the expected DNS name for certificate verification.

```sh
timeout 12s openssl s_client -connect 192.0.2.40:443 \
  -servername web.example.net -verify_hostname web.example.net \
  -verify_return_error -brief </dev/null
```

`-servername` sends SNI; it does not by itself check the certificate's name. `-verify_return_error` stops on verification failures (`s_client` can otherwise continue for diagnostics). Look for negotiated protocol/cipher and `Verification: OK`. A successful handshake is **not an HTTP response**. When needed, repeat with `-alpn h2,http/1.1` and omit `-brief` to inspect selected ALPN. Avoid recording the full default transcript: it may include session material. For a STARTTLS service use its application upgrade, e.g. `-starttls smtp` on its submission port, rather than sending TLS to an initial plaintext greeting.

* Wrong certificate/name mismatch: check SNI routing, the expected name and the leaf certificate's SANs. Expiry/not-yet-valid: check leaf and intermediates, then the client clock. Unknown issuer: differentiate an omitted intermediate from an untrusted root. The server normally sends its leaf and required intermediates, not the root.
* `-showcerts` displays what the peer **sent**, not a verified path. Compare public certificates from the service owner locally:

  ```sh
  openssl x509 -in leaf.pem -noout -subject -issuer -dates -ext subjectAltName -fingerprint -sha256
  openssl verify -purpose sslserver -verify_hostname web.example.net \
    -CAfile approved-roots.pem -no-CApath -no-CAstore \
    -untrusted intermediates.pem leaf.pem
  ```

  `leaf.pem: OK` validates against the supplied roots and intermediates for that purpose/name at the current time; it does not establish revocation status. `-untrusted` supplies chain-building candidates, not roots. For a live test using a designated CA bundle, add `-verifyCAfile approved-roots.pem` to `s_client`.
* A TLS alert about a required client certificate concerns **client** authentication; changing the client trust store for the server certificate will not supply a client identity. A plaintext response or “wrong version number” often means a port/protocol mismatch.

Local reference: `openssl-s_client(1ssl)`, `openssl-verify(1ssl)`, `openssl-x509(1ssl)`.
