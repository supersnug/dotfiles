# virt-pki-validate — check libvirt TLS files by role

For a user-scoped TLS client run `virt-pki-validate --user client` as that user. For an authorized system server check, show and run `/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-pki-validate --system server`. Use `trust` to check CA material separately. These commands check local files and permissions; they do not connect to a daemon. Running the user check as root would inspect a different home directory.

Resolve missing files against the certificate directory actually configured for the endpoint; `--path "$pki_dir"` selects a custom layout. A clean result does not prove the remote hostname matches the certificate or that the authenticated client's DN is allowed. Check those separately and retry the original TLS connection. Keep private keys in place. See `virt-pki-validate --help` and `man virt-pki-validate`.
