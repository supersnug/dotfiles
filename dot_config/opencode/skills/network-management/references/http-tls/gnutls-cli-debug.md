# gnutls-cli-debug — interpret a TLS compatibility report

Unlike [gnutls-cli](gnutls-cli.md), this diagnostic attempts **multiple connections with different handshakes**. Use a normal, validating client first. Reserve a capability comparison for a named staging instance you administer, in a window that permits the additional handshakes.

`gnutls-cli-debug --help` describes the port and application protocol modes without making a connection. In an existing report, read each line as a result for **that attempted negotiation**. “No” for one combination can be the expected consequence of server policy, the client build, or an intermediary; a supported capability need not be negotiated by real clients. Do not infer certificate trust or HTTP availability from the capability list. Confirm the specific intended negotiation and name with `gnutls-cli`.

Local reference: `gnutls-cli-debug(1)`.
