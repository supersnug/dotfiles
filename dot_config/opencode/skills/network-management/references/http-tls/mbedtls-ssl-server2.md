# mbedtls_ssl_server2 — inspect an Mbed TLS server fixture

`mbedtls_ssl_server2` and `mbedtls3_ssl_server2` are configurable TLS test servers. `mbedtls_ssl_server2 help` prints available options; `mbedtls_ssl_server2 build_version=1` prints the build version and exits. With no arguments the server may listen on **all interfaces**.

For an existing test fixture, inspect `server_addr`, `server_port`, `crt_file`, `key_file` and `auth_mode` in its launch configuration. A listener intended for a host-local test should specify `server_addr=127.0.0.1`; a dedicated test certificate should contain the DNS SAN used by the validating client. Default example credentials are for tests only. `dtls=1` selects UDP/DTLS, which cannot be reached with an ordinary HTTPS client.

Compare with [mbedtls_ssl_client2](mbedtls-ssl-client2.md) from the same stack first. A successful self-test does not prove another implementation's default protocol policy or trust store will match.

Local reference: `mbedtls_ssl_server2 help`, `mbedtls3_ssl_server2 help`.
