# nfs-fh-verify — validate a signed filehandle offline

Use an administrator-provided test fixture: one hex filehandle per line, generated for an export using `sign_fh`, and the corresponding protected signing-key file. On the system entrusted with that key:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/nfs-fh-verify -q -k /etc/nfs/fh-signing.key < signed-handles.hex
```

`-q` reports verdicts without echoing handles. `OK` proves a matching signature, not present-day file access. `BAD` can mean an unsigned export or a different key; `MALFORMED` indicates a fixture encoding or length problem. Exit 2 means a setup error such as an unreadable key. Confirm the fixture's provenance and key generation before interpreting a mismatch. See `nfs-fh-verify(8)`.
