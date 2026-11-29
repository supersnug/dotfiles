# poff

`poff` signals running `pppd` processes. Read `man 1 pon` or use `poff -h`. A bare `poff` disconnects the only running daemon; `-a` selects all of them. Neither is a status check. Other options can redial or toggle debugging.

The installed `/usr/bin/poff` matches a named provider by searching process text for `pppd call NAME`; that is not a unique service or interface identifier. First correlate the peer and PID via the [owner checks](pppd.md). If a supervisor owns it, use the supervisor for a requested disconnect. Consider `poff "$peer"` only for an authorized standalone peer with one unambiguous match. Afterwards verify that the selected interface/routes went away and unrelated links stayed up. Signal delivery does not prove the manager will keep the link down.
