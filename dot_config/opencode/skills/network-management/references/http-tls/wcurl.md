# wcurl — preview a download's actual curl options

`wcurl` is a file-download wrapper from the `curl` package. To understand an apparent redirect, retry, filename or timestamp difference without contacting the server:

```sh
wcurl --dry-run --output status.download.txt -- https://files.example.net/status.txt
```

The output shows the planned `curl` arguments. Look for redirect following, retries, remote timestamps and the output path. This mode proves neither reachability nor successful retrieval. For an approved download, remove `--dry-run` in a fresh working directory; verify the resulting file, since a no-clobber policy can choose a suffixed name.

Use [curl](curl.md) directly for first-hop HTTP status, a single attempt or precise timings. `--curl-options` splits on whitespace; do not build that argument from external input.

Local reference: `wcurl(1)`.
