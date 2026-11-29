# PCP bpftune Remove — metrics deregistration helper

`/var/lib/pcp/pmdas/bpftune/Remove` sources the PCP management functions, selects the `bpftune` agent and calls `pmdaRemove`. This concerns the metrics agent registration. It is neither a status command nor a rollback of sysctls changed by bpftune.

If monitoring disappeared but tuning continues, inspect the local service journal and current registration, then query `bpftune -q tuners` or `bpftune -q jstatus` directly. Do not execute the removal helper to test whether the integration is present.

Local sources: `/var/lib/pcp/pmdas/bpftune/Remove` and adjacent `README`.
