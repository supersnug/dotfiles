# ip6tables-legacy — IPv6 rules on the legacy backend

`ip6tables-legacy --version` identifies the backend; `ip6tables-legacy -t filter -S` inspects policies and ordered rules. For a suspected legacy drop, compare `ip6tables-legacy -nvxL INPUT` over the relevant interval with the current nft/inet view. That counter read covers local input only and does not reset counters.

Keep a distinct [IPv6 legacy snapshot](ip6tables-legacy-save.md); the unsuffixed IPv6 save/apply tools here target nf_tables. For recovery coordinate other writers and [restore the matching legacy file](ip6tables-legacy-restore.md). An empty legacy chain cannot establish that IPv6 is unfiltered on the host.

Local references: `man ip6tables`, `man xtables-legacy`.
