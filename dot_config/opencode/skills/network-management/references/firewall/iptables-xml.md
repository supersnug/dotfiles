# iptables-xml — turn a saved ruleset into an XML report

`iptables-xml < SAVED_RULES` emits XML describing tables, chains, match conditions and actions. The `xml` subcommand of either multi-call binary performs this conversion too. The input format is `iptables-save`, not `iptables -L` text. Work on a trusted local file; this filter needs no access to kernel rules.

Use `-v` to include original rule lines in comments while checking an audit report. `-c` combines some consecutive identical matches with different targets, so omit it for near line-by-line comparisons. Distinguish jumps to chains from terminal verdicts. XML output is not a restore file and may expose addresses, rule comments and internal names; keep the original save file as the authoritative snapshot.

Local reference: `man 1 iptables-xml`.
