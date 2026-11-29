# nsec3hash — check an NSEC3 owner by calculation

```sh
nsec3hash -r 1 0 0 - service.example.test.
```

In `-r` mode the arguments mirror an NSEC3 record: algorithm, flags, extra iterations, salt, followed by the **original fully qualified name**. Here `1 0 0 -` means SHA-1, no flags, zero extra iterations, no salt. Use the actual parameters from the signed data; flags do not affect the hash value. The older positional mode uses a different order: `salt algorithm iterations name`.

For an exact owner, compare the final field of the `-r` output (the computed hash) with the first label of the NSEC3 owner in the zone. For nonexistence proofs, the hash may instead fall inside a covered interval, including an interval wrapping the end of the hash space. A computed hash does not verify signatures, wildcard/closest-encloser proofs or the opt-out semantics. Check the full signed file with [dnssec-verify](dnssec-verify.md) or a response with [delv](delv.md). See `man nsec3hash`.
