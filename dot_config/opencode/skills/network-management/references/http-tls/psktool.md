# psktool — recognize TLS pre-shared-key provisioning failures

GnuTLS `psktool` generates a random TLS pre-shared key for a named identity and stores it in a PSK file. This is provisioning, not a connectivity test. `psktool --help` identifies the `--username`, `--keysize` (bytes) and `--pskfile` options without generating a key.

When a managed PSK service rejects a client, confirm both sides expect **PSK**, the intended identity matches exactly, and their key provisioning revisions agree. Use the site's secret manager or provisioning records to compare revisions; never print, upload, diff or log PSK files. Generating a replacement on just one side will not fix mismatched peers. In a certificate-based deployment, investigate trust/name validation instead.

Local reference: `psktool(1)`.
