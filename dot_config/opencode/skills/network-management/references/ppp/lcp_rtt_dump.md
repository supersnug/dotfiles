# lcp_rtt_dump

This Perl utility decodes the measurement file written by the `pppd` option `lcp-rtt-file`. The optional first argument is its path; the default is `/run/ppp-rtt.data`. These are LCP echo timings to the PPP peer, not packet contents or end-to-end application latency.

For an existing known producer, check `stat -- "$rttfile"` for ownership and freshness, then run `lcp_rtt_dump "$rttfile"`. The output gives status, echo interval, ring position, element count and indexed timestamp/RTT/loss samples. The installed script prints physical ring order, including unused slots: do not read the last line as the newest observation. Recheck timestamps against the target link's lifetime. A missing or stale file does not establish link failure. References: `/usr/bin/lcp_rtt_dump` and `man 8 pppd`.
