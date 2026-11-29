# certmgr — examine Mono's certificate stores

```sh
certmgr -list -c Trust
certmgr -list -c -m Trust
```

The first view is the calling user's trusted roots; `-m` selects the machine store. `CA` is the intermediate CA store, while `Disallowed` holds distrusted roots. Check the same user and store scope as the failing Mono process, and match the actual certificate rather than just its display name.

If OpenSSL succeeds and Mono fails, compare trust sources before changing anything. Do not use `certmgr -ssl` as a display-only test: it can import certificates from the peer. For the separate `HttpListener` server binding, use [httpcfg](httpcfg.md).

Local reference: `certmgr(1)`.
