# virt-pki-query-dn — read a certificate's libvirt distinguished name

Run `virt-pki-query-dn "$client_cert_pem"` on the public client certificate used for the connection. Compare the emitted DN, including field ordering and escaping, to the active TLS daemon's `tls_allowed_dn_list` if that policy is configured. A certificate's filename, DNS name or common name alone is not the full DN.

This operation needs no system libvirt connection or private key. A match describes an identity allowed by that list; it does not validate the certificate chain, expiry, or client permissions for an RPC. Use [virt-pki-validate](virt-pki-validate.md) for local file checks. See `man virt-pki-query-dn`.
