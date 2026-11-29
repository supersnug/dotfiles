# smbtar — interpret and replace a legacy archive wrapper

`smbtar` wraps `smbclient` tar mode. The installed script passes its password argument on the child command line, and verbose operation can expose job details. For an authenticated backup, use `smbclient` with an existing ticket instead. This example archives only a named test fixture to a fresh private directory:

```sh
out=$(mktemp -d) && smbclient //files.example.org/projects --use-kerberos=required -Tc "$out/fixture.tar" health.txt &&
    tar -tf "$out/fixture.tar"
```

Check the listing and test a local extraction before trusting an archive. When reviewing an old job, `smbtar -r` means **restore onto the share**; incremental or archive-bit reset modes may modify remote attributes during a backup. Inspect the job definition rather than replaying it. See `smbtar(1)` and `smbclient(1)`.
