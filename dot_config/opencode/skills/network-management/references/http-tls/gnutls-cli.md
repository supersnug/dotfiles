# gnutls-cli — test one TLS handshake with GnuTLS

```sh
timeout 12s gnutls-cli --port=443 --sni-hostname=web.example.net \
  --verify-hostname=web.example.net --alpn=h2 192.0.2.40 </dev/null
```

The address selects the peer, SNI requests the virtual host, and `--verify-hostname` names the identity to authenticate. Use the ordinary hostname operand when no address override is needed. Inspect the certificate status, negotiated description and ALPN. EOF terminates application input; no HTTP request has been sent. Receiving no ALPN selection is distinct from failing certificate verification.

Use `--x509cafile=approved-roots.pem` for a private CA when policy calls for it. If another client succeeds, compare trust source, hostname and which endpoint each client reached (including HTTPS proxies). `gnutls-cli --list` describes the local build's algorithms; it does not report server support. For a service whose TLS begins after an application greeting, see `--starttls-proto` in the manual.

Local reference: `gnutls-cli(1)`.
