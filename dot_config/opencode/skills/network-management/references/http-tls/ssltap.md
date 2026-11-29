# ssltap — interpret a TLS record diagnostic from an isolated fixture

NSS `ssltap` is a **listening TCP proxy**, not an offline parser or a validating TLS client. With SSL parsing enabled (`-s`) it can describe observed records and write any detected certificates into the working directory. Its default rendezvous port is 1924; specifying a different port does not establish a loopback-only bind.

When interpreting an existing synthetic test trace, locate the initial ClientHello, server response or alert, and which side closed. Some handshake records are encrypted with modern TLS; an absent decoded certificate does not mean no certificate was sent. An observed certificate is not proof of a trusted chain.

For ordinary endpoint triage use [openssl](openssl.md) or [gnutls-cli](gnutls-cli.md), which do not require proxying application traffic. Restrict any record diagnostic to a dedicated, credential-free fixture; the tool can expose raw bytes, including plaintext before TLS begins. `man ssltap` describes its output without opening a listener.

Local reference: `ssltap(1)`.
