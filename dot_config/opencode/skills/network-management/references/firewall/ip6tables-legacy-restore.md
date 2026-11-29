# ip6tables-legacy-restore — replace legacy IPv6 tables

This is the legacy IPv6 `restore6` entry point. Verify a candidate with `ip6tables-legacy-restore --test CANDIDATE`; look for table/line errors, missing matches and unsupported targets. Save the current legacy IPv6 state independently before applying. `-c` imports counts, so omit it unless the earlier counts should intentionally carry over.

`ip6tables-legacy-restore CANDIDATE` changes runtime, replacing the previous contents of restored tables by default. Check each affected table after failure or success; verify IPv6 neighbor and application behavior. For rollback feed the matching legacy IPv6 baseline to the same executable. Neither `ip6tables-apply` nor the packaged `ip6tables.service` is wired to this legacy executable.

Local references: `man ip6tables-restore`, `man xtables-legacy`, `/usr/lib/systemd/system/ip6tables.service`.
