# nfsdclddb — inspect the recovery database

On a server running `nfsdcld`, the summary reports the schema version and current/recovery epochs without listing the recorded clients:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/nfsdclddb print --summary
```

It opens `/var/lib/nfs/nfsdcld/main.sqlite` by default. If `storagedir` is customized, pass `--path` and the actual database filename **before** `print`. A schema mismatch after a package rollback warrants checking the supported versions against a consistent backup. `fix-table-names` and `downgrade-schema` modify the database and are refused while the tracking daemon is running. See `nfsdclddb(8)`.
