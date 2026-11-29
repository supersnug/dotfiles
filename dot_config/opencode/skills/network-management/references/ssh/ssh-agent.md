# ssh-agent — distinguish the agent from the keys it holds

`ssh` and `ssh-add` talk to an agent through a Unix socket. In the **same user session** as the failing client, `ssh-add -l` lists fingerprints, reports an empty agent, or reports that it cannot connect. `ssh -G files.example.net` can reveal an `IdentityAgent` override that makes the client use a different socket than `ssh-add`.

If the login session uses systemd's OpenSSH agent, `systemctl --user status ssh-agent.socket ssh-agent.service` distinguishes a listening socket from a started service. An inactive service before first socket use can be normal. Other desktop agents may implement the same protocol.

For a separate, temporary signing session, run `ssh-agent -t 15m sh`, then use [ssh-add](ssh-add.md) inside that shell. `exit` ends that shell and its command-scoped agent. This avoids changing the parent environment. Do not forward an agent merely to diagnose a login: a party able to access the socket can request signatures while an identity is available.

Local reference: `ssh-agent(1)`, `ssh_config(5)` (`IdentityAgent`).
