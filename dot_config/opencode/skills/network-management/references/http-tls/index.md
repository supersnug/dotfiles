# HTTP, TLS and trust diagnostics

For a single authorized endpoint, start with [curl](curl.md) to separate transfer status from HTTP status. For a handshake failure, use the same **port, DNS name, route and trust policy** as the failing application. SNI selects the server identity; the certificate name check authenticates it; the HTTP path and status come later. Example hosts and addresses below the index are placeholders.

| Task | Utilities |
|---|---|
| Check status/timing, first redirect, download or alternate HTTP client | [curl](curl.md), [wget](wget.md), [wcurl](wcurl.md), [curl-cffi](curl-cffi.md), [curl-impersonate](curl-impersonate.md) |
| Determine the proxy selected by libproxy | [proxy](proxy.md) |
| Test SNI, hostname verification, chain and negotiated TLS | [openssl (`s_client`, `verify`, `x509`)](openssl.md), [gnutls-cli](gnutls-cli.md), [gnutls-cli-debug](gnutls-cli-debug.md) |
| Interpret a test server or record-level diagnostic | [gnutls-serv](gnutls-serv.md), [ssltap](ssltap.md) |
| Check public certificates, OCSP, or PSK identity provisioning | [certtool](certtool.md), [ocsptool](ocsptool.md), [psktool](psktool.md) |
| Inspect shared trust and distribution-generated CA bundles | [trust](trust.md), [update-ca-trust](update-ca-trust.md) |
| Check a registered provider or token's public certificates | [p11-kit](p11-kit.md), [p11tool / p11tool-32](p11tool.md), [modutil](modutil.md) |
| Check NSS database trust, CRLs or a PKCS#12 client identity | [certutil](certutil.md), [nss](nss.md), [crlutil](crlutil.md), [pk12util](pk12util.md) |
| Compare Mbed TLS stacks | [mbedtls_ssl_client2 / mbedtls3_ssl_client2](mbedtls-ssl-client2.md), [mbedtls_ssl_server2 / mbedtls3_ssl_server2](mbedtls-ssl-server2.md) |
| Decode a public cert, CRL or library error in Mbed TLS | [mbedtls_cert_app / mbedtls3_cert_app](mbedtls-cert-app.md), [mbedtls_crl_app / mbedtls3_crl_app](mbedtls-crl-app.md), [mbedtls_strerror / mbedtls3_strerror](mbedtls-strerror.md) |
| Inspect Mono's HTTPS binding or certificate stores | [httpcfg](httpcfg.md), [certmgr](certmgr.md), [cert-sync](cert-sync.md) |
| Diagnose a host WebDAV share | [chezdav](chezdav.md) |

### Browser-profile command names

These package entry points all select presets of [curl-impersonate](curl-impersonate.md):

* Chrome: `curl_chrome99`, `curl_chrome99_android`, `curl_chrome100`, `curl_chrome101`, `curl_chrome104`, `curl_chrome107`, `curl_chrome110`, `curl_chrome116`, `curl_chrome119`, `curl_chrome120`, `curl_chrome123`, `curl_chrome124`, `curl_chrome131`, `curl_chrome131_android`, `curl_chrome133a`, `curl_chrome136`, `curl_chrome142`, `curl_chrome145`, `curl_chrome146`, `curl_chrome150`.
* Edge: `curl_edge99`, `curl_edge101`. Firefox: `curl_firefox133`, `curl_firefox135`, `curl_firefox144`, `curl_firefox147`.
* Safari: `curl_safari153`, `curl_safari155`, `curl_safari170`, `curl_safari172_ios`, `curl_safari180`, `curl_safari180_ios`, `curl_safari184`, `curl_safari184_ios`, `curl_safari260`, `curl_safari2601`, `curl_safari260_ios`. Tor: `curl_tor145`.

The preset and architecture-specific names above are wrappers or parallel builds; the linked page explains their common interface and relevant differences.

`curl-config` reports build and linker settings for software using libcurl. For the installed command's protocols, TLS backend and features, use `curl --version`.
