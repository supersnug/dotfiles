# SSH and SFTP

Start on the side that owns the decision: the client selects a destination and identity; the server proves its host identity, then authorizes the user. A successful login does not guarantee SFTP access.

| Question / command | Reference |
|---|---|
| Which host, port, key and policy does this alias select? | [ssh](ssh.md) |
| Why did the server reject the connection or account? | [sshd](sshd.md) |
| What fingerprint should I trust? How do I look up a hashed host or rotate a key? | [ssh-keygen](ssh-keygen.md) |
| Which public host key is this particular endpoint presenting? | [ssh-keyscan](ssh-keyscan.md) |
| How do I authorize one public user key? | [ssh-copy-id](ssh-copy-id.md) |
| Is the intended agent available to this session? | [ssh-agent](ssh-agent.md), [gcr-ssh-agent](gcr-ssh-agent.md) |
| Is my identity loaded, and can I limit its lifetime? | [ssh-add](ssh-add.md) |
| Why is a desktop passphrase dialog appearing? | [lxqt-openssh-askpass; `/usr/lib/ssh/ssh-askpass`](lxqt-openssh-askpass.md), [gcr-ssh-askpass / gcr4-ssh-askpass](gcr-ssh-askpass.md) |
| Copy one file over SSH | [scp](scp.md) |
| Browse files or check the transfer subsystem in batch | [sftp](sftp.md) |
| Investigate a missing or read-only `Subsystem sftp` | [sftp-server; `internal-sftp`](sftp-server.md) |
| Identify the host-based authentication signer | [ssh-keysign](ssh-keysign.md) |
| Identify token provider failures | [ssh-pkcs11-helper](ssh-pkcs11-helper.md), [ssh-sk-helper](ssh-sk-helper.md) |
| Identify authentication and session processes in server logs | [sshd-auth](sshd-auth.md), [sshd-session](sshd-session.md) |

Commands use fictitious names; substitute the **single administered endpoint** and intended account. `ssh_config(5)` describes the client, `sshd_config(5)` the daemon. `known_hosts` controls which **server** the client trusts; `authorized_keys` controls which **user keys** an account accepts. Neither file contains private keys.

The `openssh` package also ships `findssl.sh` for diagnosing mismatched OpenSSL headers and libraries at build time. It does not diagnose SSH connections.
