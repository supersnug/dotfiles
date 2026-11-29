# chezdav — identify a WebDAV server's scope and access policy

`chezdav` serves a directory over WebDAV. Inspect the actual launcher for `--path`, `--readonly`, `--local`/`--public`, `--socket`, `--no-mdns`, `--realm`, and TLS configuration. `chezdav --help` lists options without publishing a share. Do not invoke it with no arguments as a test: its default share is the user's home directory.

A Unix-socket listener has no TCP port; use `ss -lx` for that case. A loopback listener won't accept remote TCP connections. On a known read-only test resource, [curl](curl.md) can distinguish a `401` challenge, `403` policy failure and `404` path error from a transport or certificate failure. A `413` on a permitted upload can be an intentional `--max-upload` limit. Browser GET success does not prove write access or that the client can perform WebDAV methods.

Local reference: `chezdav(1)` from `phodav`.
