# curl-impersonate — identify the client used in a compatibility test

This is a separate curl build. The `curl_chrome*`, `curl_edge*`, `curl_firefox*`, `curl_safari*` and `curl_tor*` commands supplied by its package are preset wrappers, not independent HTTP engines. For an existing test of **your own service**, identify the exact executable and build first:

```sh
curl -V
curl-impersonate -V
pacman -Ql curl-impersonate | grep '/usr/bin/'
```

Compare protocol features, TLS backend, and the wrapper's preset before attributing a difference to the server. The preset can change negotiation, headers and compression; a successful request from it does not establish that the real browser's trust store, certificate selection or application behavior will match. To obtain a baseline use [curl](curl.md) with ordinary verification and the same read-only URL, then consult the service's own logs for the selected protocol/status.

Local reference: `curl-impersonate --help all` and the packaged `/usr/bin/curl_*` wrapper scripts; [preset index](index.md).
