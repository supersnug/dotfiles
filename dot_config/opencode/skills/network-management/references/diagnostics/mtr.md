# mtr — compare hop replies over a short interval

Set `$peer_ip` to the numeric IPv4 address of one owned peer on the network under test (use `127.0.0.1` for a local example).

```sh
mtr -4 -n -r -c 5 -m 8 "$peer_ip"
```

Report mode (`-r`) exits after five cycles (`-c 5`); each cycle probes up to eight hops (`-m 8`). `-n` skips reverse DNS. Read `Snt`, `Loss%` and `Avg` (round-trip milliseconds) together: one missed reply out of five already shows as 20% loss.

If a middle hop misses probes but the destination replies consistently, that hop may be rate-limiting its own replies while forwarding packets normally. A short sample or a path longer than the hop limit cannot establish end-to-end loss. Use [traceroute](traceroute.md) for a single pass. `man mtr`.
