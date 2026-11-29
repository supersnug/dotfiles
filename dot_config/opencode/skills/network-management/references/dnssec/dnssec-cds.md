# dnssec-cds — evaluate a child's proposed DS change

Use on the **parent** side of an established secure delegation. Supply a trusted current DS set and child-side CDS/CDNSKEY, DNSKEY and their covering RRSIGs for the same apex. Capture the latter from the intended authorities; make sure all required RRsets were actually obtained, with consistent data.

```sh
dnssec-cds -a SHA-256 -d "$current_dsset" -f "$child_evidence" example.test.
```

By default the replacement DS set goes to stdout; no change can produce the existing set. Check exit status before interpreting output. A successful explicitly signaled transition to insecure can yield empty output; an error with empty stdout **must never** be applied as deletion. `-u` prints an update script instead (empty when nothing changes); review rather than piping it into `nsupdate`.

This authenticates the child's signal against the **existing** DS, preferring CDS over CDNSKEY by default. It does not establish initial trust for a previously unsigned delegation. File modification time participates in replay protection; preserve the state file and its timestamp rather than making a freshly touched copy and weakening the check to compensate. Avoid `-i` for analysis. After any approved parent update, query the parent-side DS and revalidate the child through a resolver after cache expiry. See `man dnssec-cds`.
