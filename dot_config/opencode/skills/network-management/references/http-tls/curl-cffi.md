# curl-cffi — compare an HTTP client using curl_cffi

The `python-curl_cffi` package ships a command with HTTP **verbs** rather than the usual curl syntax. Check a single service's initial response:

```sh
curl-cffi head --verify --timeout 10 --no-follow --headers https://web.example.net/health
```

Read the status line and only the headers needed locally. Redirects and HEAD rejection are HTTP results; a certificate exception occurs before an HTTP response. This client may use different CA data or protocol negotiation than `/usr/bin/curl`. Compare the same method, authority and redirect policy before drawing conclusions. Use [curl](curl.md) when you need a bodyless report of status and timing from a GET.

Its `.http`/HAR runner can replay requests, including credentials and state-changing methods; it is unnecessary for this diagnostic.

Local reference: `curl-cffi --help`, `curl-cffi head --help`.
