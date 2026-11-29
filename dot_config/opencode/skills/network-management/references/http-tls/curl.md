# curl — separate transfer, TLS and HTTP results

Query a **known read-only URL** on one managed service. This GET discards the body and reports only timings and status. `-q` must be the first option to ignore user `.curlrc`; proxy environment settings can still apply.

```sh
curl -q -sS --connect-timeout 5 --max-time 15 -o /dev/null \
  -w 'HTTP=%{response_code} peer=%{remote_ip} HTTP-version=%{http_version} DNS=%{time_namelookup} TCP=%{time_connect} TLS=%{time_appconnect} first-byte=%{time_starttransfer}\n' \
  https://web.example.net/health
printf 'curl exit=%s\n' "$?"
```

* Curl exit `0` means the transfer completed; a `404` or `503` can still exit `0`. Interpret status against the endpoint contract: `3xx` is a redirect (this command doesn't follow it), `401`/`403` concern authentication or authorization, `404` concerns the requested resource, `5xx` is a server or gateway response. A returned `200` alone says nothing about body validity. For a script that should fail on HTTP errors use `--fail` (usually exit `22` for `400+`).
* `HTTP=000` means no parsed HTTP status, not a response from the application. Read stderr and the exit code: `5` proxy DNS, `6` target DNS, `7` connection, `28` timeout, `35` TLS negotiation, `60` certificate verification. A timeout can also occur **after** receiving headers. Timings are elapsed **from the start**, not phase durations.
* `-I` sends **HEAD** and can yield `405` or a different route than GET. `-L` follows redirects and can switch authorities; inspect the first hop before following. Avoid including credentials, cookies or query tokens in diagnostics.

**One backend, same name:** on an approved direct path, add `--noproxy web.example.net --resolve web.example.net:443:192.0.2.40` to the command above. Keeping the URL hostname preserves SNI, certificate hostname verification and HTTP authority. Connecting to `https://192.0.2.40` with a `Host:` header changes only HTTP, too late for TLS. A proxy may otherwise be the observed `peer`, resolve the destination itself or return its own error.

For an authorized private CA, use `--cacert /path/to/approved-roots.pem` for this test. For a TLS failure inspect [openssl](openssl.md); investigate trust and names before changing any trust store. `curl -V` shows the built-in TLS backend, protocols and features, useful when another client behaves differently.

Local reference: `curl(1)`, `curl --help all`.
