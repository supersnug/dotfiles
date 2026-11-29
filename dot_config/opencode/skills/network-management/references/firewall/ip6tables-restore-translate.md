# ip6tables-restore-translate — convert an IPv6 save file

Use `ip6tables-restore-translate -f IPV6_SAVEFILE` on the saved IPv6 compatibility policy. Output is a proposed native ruleset for `ip6` rather than a command that restores the kernel. Check that all expected tables and chain policies appear and that essential IPv6 control traffic has the intended treatment.

When reconciling with translated IPv4 policy, do not mechanically merge similar rules into `inet`; that can broaden a formerly single-family allowance. Check any commented or missing translations and reconcile default policies and relative hook priorities. Keep the original file with its backend label for rollback; a reverse translator is not supplied.

Local references: `ip6tables-restore-translate --help`, `man ip6tables-restore-translate`.
