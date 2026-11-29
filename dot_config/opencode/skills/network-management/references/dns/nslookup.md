# nslookup — compare record types in one session

For a single answer use `nslookup -type=AAAA service.example.test. "$server"`. To keep the resolver constant, start `nslookup - "$server"` and enter:

```text
set type=SOA
example.test.
set type=A
service.example.test.
exit
```

The `Server`/`Address` at the top identifies the responder; read the subsequent answer for the requested host. “Non-authoritative answer” is normal for a recursive resolver and says nothing about DNSSEC validity. Fully qualify names to avoid unintended search expansion. If the answer is empty, inspect status with [dig](dig.md); if only an application differs, compare [getent](getent.md). See `man nslookup`.
