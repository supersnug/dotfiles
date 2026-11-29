# tsig-keygen — generate a named shared secret

Example for a **fresh private directory** during approved provisioning:

```sh
(umask 077 && set -C && tsig-keygen -a hmac-sha256 updater.example.test. > updater.key)
stat -c '%a %n' updater.key
```

This writes a `key` declaration to stdout; the redirection protects a new file from casual disclosure or replacement. The key name is an identifier agreed by both ends, not a DNSSEC public key and not something to publish in the zone. TSIG authenticates messages; it does not itself authorize a particular update.

Use file-based credentials with the intended client. Review server-side ACL/update policy for the precise allowed owner and types. Verify an approved transaction through its authoritative outcome. For a generated policy example use [ddns-confgen](ddns-confgen.md). See `man tsig-keygen`.
