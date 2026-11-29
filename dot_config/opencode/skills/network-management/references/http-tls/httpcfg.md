# httpcfg — check a Mono HttpListener HTTPS binding

`httpcfg -list` lists known Mono `HttpListener` certificate bindings. Run it as the account that owns the listener configuration. Compare the **configured port** and certificate with the actual listener and the DNS name in the URL.

An empty list in an administrator's login does not establish that a service account has no binding. Conversely, a listed binding does not prove the process started, the port is reachable, or a reverse proxy presents that same certificate. Use [openssl](openssl.md) for the certificate actually served. `-add`/`-del` change bindings; do not rebind a port to diagnose server trust on a client.

Local reference: `httpcfg(1)` from `mono`.
