# wget — check a download without saving a response body

```sh
wget --spider --server-response --tries=1 --timeout=8 --max-redirect=0 \
  https://files.example.net/releases/status.txt
printf 'wget exit=%s\n' "$?"
```

`--spider` checks the resource without downloading it to a file. `--server-response` prints HTTP response headers to stderr; inspect them locally because they can include cookies or signed redirect URLs. `--max-redirect=0` exposes the original redirect instead of fetching the next hop. `--timeout` sets DNS, connect and idle-read timeouts, not a total deadline.

An HTTP `403`/`404` or `5xx` is a response, while a host lookup error occurs before HTTP. Common Wget statuses: `4` network failure, `5` certificate verification failure, `6` authentication failure, `8` server error response. A server that rejects HEAD can still serve GET. To test an actual authorized download, use `wget --tries=1 --timeout=8 -O ./new-download.part URL` in a fresh directory: `-O` can truncate its destination even on failure. Check status and the expected digest before using the file.

If the service uses a private CA, pass its approved bundle with `--ca-certificate=FILE`. Check proxy and CA selection in the calling user's environment and wgetrc when Wget and [curl](curl.md) disagree.

Local reference: `wget(1)`, `wget --help`.
