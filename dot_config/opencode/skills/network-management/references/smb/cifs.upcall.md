# cifs.upcall — supply credentials to the kernel CIFS client

For a Kerberos mount, the kernel requests a `cifs.spnego` key. `request-key` starts this helper with a kernel-provided key ID. Manually running it with an invented ID cannot verify authentication.

```sh
cat /etc/request-key.d/cifs.spnego.conf
klist -s
findmnt -M /mnt/projects -o SOURCE,OPTIONS
```

Check the ticket as the affected user and compare its UID with the mount's `cruid`. If the mount never completed, inspect the proposed UNC and options instead. By default the UNC hostname is used for the service principal; correct that name or its principal registration rather than enabling trust in reverse DNS. See `cifs.upcall(8)`.
