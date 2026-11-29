# lcp_rtt_exporter

The installed `/usr/bin/lcp_rtt_exporter` is a one-shot CGI-format Prometheus exporter, not a listening service. It reads the fixed `/run/ppp-rtt.data` and summarizes samples from the last 60 seconds. It takes no interface or alternative filename argument.

First verify that the intended daemon writes that exact `lcp-rtt-file`; check its timestamp with `stat /run/ppp-rtt.data`. Running `lcp_rtt_exporter` locally prints headers and `lcp_rtt_status`, plus average/min/max RTT and summed loss when fresh samples exist. Status `-1` for an empty recent window is different from a read failure. For another file use [lcp_rtt_dump](lcp_rtt_dump.md); do not change the producer or publish an endpoint merely to inspect it.
