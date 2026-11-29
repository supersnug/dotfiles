# cert-sync — understand a Mono trust-store synchronization

`cert-sync` reconciles Mono's CA store to a supplied PEM bundle. It can **remove extra entries as well as add missing ones**. The default target is the machine store; `--user` targets the calling user's store. It is an update operation, not a dry-run comparison.

First identify the failing Mono account/store with [certmgr](certmgr.md), and verify that the distribution-generated TLS bundle has the independently approved issuer. If an authorized maintenance task calls for synchronization, preserve the prior trust inputs/store and account for any locally required CA before applying `cert-sync --user /path/to/approved-complete-bundle.pem` for that user. A one-certificate PEM is not a replacement for the full bundle. Verify the resulting roots and the actual application; restoring the approved prior trust set is the rollback.

Local reference: `cert-sync(1)`.
