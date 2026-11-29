# pmdabpftune.python — bpftune metrics for Performance Co-Pilot

The packaged PCP metrics agent obtains JSON through the local `bpftune -q jstatus` query. Its metrics are based on tuners and tunables discovered at initialization; values may be cached between fetches. It is not another kernel tuner.

For a missing metric, compare the local running tuners and `jstatus` with the expected metric and the PCP service's own diagnostics. No JSON from an inactive daemon is different from a zero-valued tunable. A file in the PCP plugin directory does not imply the agent was registered or that PCP is installed. No installation, removal or new service is necessary to read bpftune's status directly.

Local sources: `/var/lib/pcp/pmdas/bpftune/pmdabpftune.python` and adjacent `README`.
