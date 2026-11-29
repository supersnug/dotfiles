# nss — list certificates in an NSS database

The `nss` executable has a small `db` frontend in addition to the more detailed [certutil](certutil.md). Its name here refers to Mozilla Network Security Services, not glibc's Name Service Switch.

```sh
nss db --help
nss db --path /path/to/existing-nssdb --list-certs
```

Use the application's existing database directory. The list lets you establish whether a certificate is present in that database before inspecting its trust flags or verifying its usage with `certutil`. A missing nickname can mean a different user profile or database; do not create a new one to fix a lookup failure.

Local reference: `nss --help`, `nss db --help`.
