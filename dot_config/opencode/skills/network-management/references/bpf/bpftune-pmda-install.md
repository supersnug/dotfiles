# PCP bpftune Install — metrics registration helper

`/var/lib/pcp/pmdas/bpftune/Install` is a PCP lifecycle script, not a bpftune query. It sources PCP's environment and management functions, selects a Python agent and domain 486, and calls `pmdaInstall`. Its presence identifies an optional integration; it does not prove the metrics domain is registered.

For a read-only audit, inspect the packaged `Install`, `README` and [agent](pmdabpftune.md); compare the direct `bpftune -q jstatus` result with the existing metrics service. Running the installer would change the PCP configuration and is unnecessary for local network observations.
