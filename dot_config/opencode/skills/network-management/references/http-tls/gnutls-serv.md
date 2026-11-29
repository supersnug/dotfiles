# gnutls-serv — distinguish test-server capabilities from deployed policy

`gnutls-serv` is GnuTLS's diagnostic TLS server. `gnutls-serv --list` reports local algorithms and modes without opening a test listener. The installed options include `--http`, `--port`, `--x509certfile`, `--x509keyfile`, `--sni-hostname` and `--alpn`; these apply to this test program, not to the production web server.

When an existing isolated fixture fails, check the configured mode (HTTP vs echo), priority string and certificate chain. `--sni-hostname-fatal` can reject the wrong SNI, and `--alpn-fatal` makes lack of ALPN overlap fatal. A client can also reject the fixture's CA or SAN after negotiation. Validate with [gnutls-cli](gnutls-cli.md) using the intended DNS name and test CA; use [curl](curl.md) only if the fixture is in HTTP mode.

Running the server without `--list` or help may open a listener; a high port does not limit it to loopback. Use only an isolated test environment and dedicated test identities when a fixture is explicitly needed.

Local reference: `gnutls-serv(1)`.
