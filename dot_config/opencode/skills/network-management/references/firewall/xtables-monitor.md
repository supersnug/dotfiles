# xtables-monitor — watch compatibility rules change

For unexpected IPv4 policy drift, first obtain a scoped baseline; then observe `xtables-monitor -e -4` during the relevant local service operation. `-6` selects IPv6. Stop with Ctrl-C. Creation/deletion events and a `NEWGEN` line can connect a committed change with a PID and executable name. Correlate its timestamp with the service journal and check the final state with the matching save client.

This watches future nft-backed compatibility events; it is not a replay of prior changes or a monitor for legacy tables. `-t` consumes trace events for packets already marked for tracing; it can expose packet metadata and is unnecessary for identifying a ruleset writer. An idle event stream is normal if no rules changed during the observation interval.

Local reference: `man xtables-monitor`.
