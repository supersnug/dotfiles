# adig — issue a specific DNS question with c-ares

```sh
adig -r @"$server" service.example.test. A +tries=1
adig -r @"$server" service.example.test. A +tries=1 +tcp
```

Use the installed c-ares CLI when an application based on that library behaves differently from BIND's `dig`. `-r` skips adigrc; an IP-literal server and a trailing dot hold destination and search behavior constant. Compare question, response status, TTL, authority, and any truncation or transport errors before reducing display sections.

Retry without the explicit server only for names suitable for the default resolver. A difference can reflect resolver selection rather than the remote record. This tool can reproduce library-level behavior but not an application's custom c-ares channel settings, proxy, cache or namespace. See `adig -h` and `man adig`.
