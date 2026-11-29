# ip6tables-save / ip6tables-nft-save — export nf_tables IPv6 compatibility state

Run `ip6tables-save` before changing IPv6 policy; its explicit name is `ip6tables-nft-save`, and the nft dispatcher shorthand is `save6`. Use `ip6tables-save -c -t filter` for an IPv6 filter counter baseline. For recovery omit `-t` to capture other available tables as well.

Label the file with family and backend: a save-format file need not contain any address literals that make its family obvious. Confirm the expected chain declarations and `COMMIT` markers; compare counter-free output for policy drift. A saved IPv6 filter table omits `inet` native policy shared by both IP versions. Apply only with [ip6tables-restore](ip6tables-restore.md) to the intended owner.

Local reference: `man ip6tables-save`.
