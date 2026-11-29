# nl-link-stats

Use named counters for a small repeatable sample:

```sh
nl-link-stats --list
nl-link-stats --name=lo rx_bytes tx_bytes rx_dropped tx_dropped
```

`--list` gives the counter spellings this build understands. Each sample prints `interface.counter value`. Compare two samples from the same interface instance over a known interval for a rate or drop delta; raw totals alone do not date a problem. If a value goes backwards, check whether the link was recreated or its counters reset.
