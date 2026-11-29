# iptables-translate — convert one IPv4 rule to nft syntax

`iptables-translate -A INPUT -p tcp --dport 443 -j ACCEPT` prints a command targeting `ip filter INPUT`; it does not inspect or alter the live firewall. Use it as an ordinary user to review what a known rule would mean in a migration. Compare the emitted match, counter and verdict with the original.

The output assumes the named table and chain exist. It does not create base hooks, establish ordering among surrounding rules or check for duplicate allowances. Commented/untranslated output or an extension error requires manual review. Do not execute the output as a shell script; integrate reviewed rules into the native owner's candidate and validate the complete file.

Local reference: `man iptables-translate`.
