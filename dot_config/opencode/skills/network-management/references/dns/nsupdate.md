# nsupdate — review a conditional dynamic update

First query the current RRset and SOA directly on the intended authoritative view. Confirm dynamic updates are the zone owner's workflow; editing its base text file can conflict with the journal. For a new record, a prerequisite can prevent overwriting concurrent work.

For an approved draft, start `nsupdate -k "$update_key"` and enter the following **without blank lines**:

```text
zone example.test.
prereq nxrrset service.example.test. A
update add service.example.test. 300 A 192.0.2.10
show
quit
```

`show` displays the queued transaction; `quit` abandons it. **`send` or an empty input line submits it.** For a real change, confirm target primary (explicit `server` if necessary), prerequisites, owner, TTL, RDATA and scope before sending. File credentials avoid exposing the TSIG secret in process arguments. Keep one zone per transaction.

`YXRRSET` on this prerequisite means the RRset already exists: reread it rather than dropping the guard. `REFUSED` suggests checking update policy/view; `NOTAUTH` may involve the server or authentication (inspect the detailed TSIG error). After an uncertain response, query the primary before retrying. Verify the resulting RRset and serial there, then on secondaries; recursive caches can still have the previous answer. See `man nsupdate`.
