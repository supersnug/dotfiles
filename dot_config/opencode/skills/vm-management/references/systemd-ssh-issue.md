# systemd-ssh-issue — interpret the guest's vsock login hint

The guest's generated SSH socket unit can populate `/run/issue.d/50-ssh-vsock.issue` for display on its console. Inspect the file in the intended guest. To preview what the installed helper would report without editing the banner, use `/usr/lib/systemd/systemd-ssh-issue --issue-path=- make-vsock` there.

The displayed CID helps identify a transport endpoint. The hint does not prove that a socket is listening, that the host selected the right VM, or that a login is authorized. Compare it with the current VM and the [guest socket](systemd-ssh-generator.md). See `man systemd-ssh-issue`.
