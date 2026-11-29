# ssh-add — compare an agent identity to the intended public key

```sh
ssh-keygen -lf ~/.ssh/files_admin.pub
ssh-add -l
```

Compare fingerprints, not filename comments. “The agent has no identities” means the socket answered; “Could not open a connection” means the client could not reach an agent. Resolve the latter in [ssh-agent](ssh-agent.md) before trying to load anything.

If the owner wants this specific key available for a short interval, `ssh-add -t 15m ~/.ssh/files_admin` loads it into the current agent and asks for the passphrase locally if required. Re-run `ssh-add -l`. `ssh-add -T ~/.ssh/files_admin.pub` performs a local signing/verification test and may require the owner's confirmation or token touch. This does not test remote authorization.

`ssh-add -d ~/.ssh/files_admin.pub` removes that identity from the current agent; the key files and server authorization remain. Avoid `-D` when other identities share the agent.

Local reference: `ssh-add(1)`.
