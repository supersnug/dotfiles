# iptables-save / iptables-nft-save — export nf_tables IPv4 compatibility state

`iptables-save` prints a restorable representation on stdout; `iptables-nft-save` selects the same backend explicitly (`save4` under `xtables-nft-multi`). Use `iptables-save -t filter` for a focused review or omit `-t` for a before-change baseline across available IPv4 tables. `-c` includes packet and byte counts; omit it when comparing policy without counter churn. A named table query may trigger module loading.

A table block begins with `*TABLE`, lists policies/chains and rules, and ends with `COMMIT`. Capture into a new private user-owned file and check exit status, stderr, expected blocks and final `COMMIT` before relying on it. Redirection can create an empty file on command failure. This view excludes IPv6, legacy IPv4 and general native nftables objects; a compatibility warning makes the snapshot unsuitable as a complete native backup. Pair it with [iptables-restore](iptables-restore.md).

Local reference: `man iptables-save`.
