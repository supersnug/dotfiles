# plog

`plog` tails traditional PPP logs. `/usr/bin/plog` uses `/var/log/ppp.log` if nonempty; otherwise it filters `/var/log/syslog` for `pppd` or `chat`. It forwards arguments to `tail`. Multiple peers may share the same file. Missing files are common on journal-only systems; silence does not mean no PPP session.

For state without collecting log text, prefer `systemctl show "$unit" -p MainPID -p ActiveState -p SubState -p Result` and check the matching interface. For a specific service incident, restrict any local journal review to that instance and time window; report the phase and outcome, not log transcripts. Debug and conversation logs may contain authentication data. See `man 1 pon` for the wrapper family.
