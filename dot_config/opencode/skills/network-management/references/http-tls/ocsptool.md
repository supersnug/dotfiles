# ocsptool — check an existing OCSP response offline

For a response retained by the service owner, inspect its public metadata first:

```sh
ocsptool --response-info --load-response response.der
ocsptool --verify-response --load-response response.der \
  --load-chain service-chain.pem --load-trust approved-roots.pem
```

Use the service's certificate chain and independently approved trust anchors. Compare the response's certificate ID/serial and issuer with the intended certificate, and check `thisUpdate` and `nextUpdate` against the current time. A successful OCSP protocol response can still contain `revoked` or `unknown`; a `good` entry for the wrong certificate or an expired response is not evidence about this service now.

`--response-info` decodes, while `--verify-response` checks the signed response. A responder-chain failure calls for the correct issuer/delegated signer and trust data, not acceptance of the printed status. These file-based operations do not contact the responder.

Local reference: `ocsptool(1)`.
