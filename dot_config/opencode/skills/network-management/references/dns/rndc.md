# rndc — authenticated queries to the BIND control channel

If this account already has the appropriate control configuration and key:

```sh
rndc status
rndc zonestatus example.test.
```

`status` confirms a working control channel and reports daemon version and general state. `zonestatus` identifies the loaded file, current serial and zone features. In a multi-view setup specify the class and intended view after the zone. Compare with `dig @"$authority" example.test. SOA +norecurse` from a client matching that view.

Control traffic normally uses TCP 953 with a shared key; it is separate from DNS on port 53. Connection refused suggests a listener/address mismatch or inactive server, while authentication failures call for checking key name, algorithm, time and matching configuration without revealing the secret. Lack of key access is not evidence of a DNS outage. Use the root skill's privilege instructions if local control access requires approval.

`reload`, `reconfig`, `freeze`, `thaw` and `flush` change server state. `reconfig` handles configuration/new zones but does not reload existing zone files; select a scoped operation only after preflight and approval. Verify control state **and** the original DNS query afterward. See `man rndc`, `man rndc.conf`.
