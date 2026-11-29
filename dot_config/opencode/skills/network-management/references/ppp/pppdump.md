# pppdump

`pppdump` renders an offline file produced by the `pppd` `record` option. Its input is a PPP byte-stream recording, not a pcap or `lcp-rtt-file`. `-h` means **hex output**, not help; without a filename it consumes stdin. Use `man 8 pppdump` for usage.

It has no live interface selector and cannot identify the current daemon. For an existing artifact, use file provenance (producer, peer, time and access permissions) rather than rendering the recording to identify the link. Its decoded output can include payload and authentication exchanges. For normal diagnostics, use [pppstats](pppstats.md) or [LCP echo measurements](lcp_rtt_dump.md) without enabling recording or collecting a transcript.
