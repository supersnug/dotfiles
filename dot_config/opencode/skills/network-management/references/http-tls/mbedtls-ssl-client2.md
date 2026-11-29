# mbedtls_ssl_client2 — reproduce client behavior with the matching Mbed TLS build

`mbedtls_ssl_client2` and `mbedtls3_ssl_client2` are diagnostic clients from the two packaged Mbed TLS lines. Select the line used by the failing application. `mbedtls_ssl_client2 help` prints the `name=value` interface; use `build_version=1` to print the build version and stop.

For an approved service, specify verification explicitly rather than relying on the example program's defaults:

```sh
timeout 12s mbedtls_ssl_client2 server_name=web.example.net server_addr=192.0.2.40 \
  server_port=443 request_page=/health auth_mode=required ca_file=approved-roots.pem
```

`server_name` supplies the expected hostname while `server_addr` selects the endpoint. The client performs a handshake and sends application data, so choose a read-only path. Check certificate verification, selected protocol and response separately. Demo credentials and built-in CAs are not substitutes for production identity or trust. [mbedtls_strerror](mbedtls-strerror.md) decodes negative error codes.

Local reference: `mbedtls_ssl_client2 help`, `mbedtls3_ssl_client2 help`.
