# named-rrchecker — validate one RDATA fragment

```sh
printf '%s\n' 'IN MX 10 mail' | named-rrchecker -o example.test. -p
```

Supply exactly `CLASS TYPE RDATA`, without owner or TTL. Here `-o` supplies an origin for the relative exchange `mail`; `-p` prints the parsed record in presentation format. Check that the normalized exchange is the intended absolute target. For TXT data, DNS quoting and shell quoting are separate; preserve the intended DNS quotes in the input.

If a full zone line fails, remove its owner and TTL before concluding the RDATA is bad. A successful parse checks neither target existence nor zone-level constraints (for example CNAME coexistence). Verify those with [named-checkzone](named-checkzone.md). See `man named-rrchecker`.
