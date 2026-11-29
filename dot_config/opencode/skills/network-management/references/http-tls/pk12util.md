# pk12util — identify a client-certificate bundle without importing it

When a service owner needs to identify their own PKCS#12 file locally, `pk12util -l identity.p12` lists its entries rather than importing them into an NSS database. Compare certificate subject, issuer, validity and usage with the client identity required by the service. Have the owner enter any bundle password at the local prompt. Do not request the bundle or password in chat, or use a command-line password.

A decoding/password error occurs before any TLS connection. A successful listing does not install an identity, prove the app can access its private key, or establish server-side trust in the issuing CA. If the identity is already installed, use [certutil](certutil.md) against the intended database; avoid exporting another copy for diagnostics.

Local reference: `pk12util(1)`.
