# sshd-auth — recognize the authentication stage

`/usr/lib/ssh/sshd-auth` is the daemon's internal program for completing user authentication. Its name in a server log is not a second service to start. `SshdAuthPath` is a test-oriented path override.

For a public-key rejection, match the time, account and client address in the daemon's journal with a single client attempt. Check `AuthenticationMethods`, `AuthorizedKeysFile`, account restrictions and the effective `Match` policy via [sshd](sshd.md). A missing-helper execution error instead calls for `pacman -Qkk openssh` and a check that the daemon and helper belong to the same installation.

Local reference: `sshd_config(5)` (`SshdAuthPath`), `sshd(8)`.
