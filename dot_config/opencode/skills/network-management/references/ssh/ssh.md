# ssh — resolve client policy and locate a failed login

Start with a trusted local configuration. `ssh -G` evaluates it and exits without opening an SSH session; `Match exec` in that configuration can still run a local command and canonicalization can resolve names.

```sh
ssh -G files.example.net | grep -E '^(hostname|user|port|proxyjump|identityfile|identityagent|identitiesonly|hostkeyalias|userknownhostsfile|stricthostkeychecking) '
ssh -Q key
```

`hostname`, `user` and `port` are the actual destination, even if the argument is an alias. Check `proxyjump` and `hostkeyalias` before investigating the wrong machine. `identityfile` can occur more than once. `-Q` reports **supported** algorithms, not what this host enables or negotiates. For most single-valued settings, first value wins: command line, user config, system config. Put a specific `Host` rule before a broad default.

For an already verified host and a key authorized for this account, a fresh, noninteractive test can run a no-op on the server:

```sh
ssh -v -T -S none -o BatchMode=yes -o StrictHostKeyChecking=yes \
  -o ConnectTimeout=8 -o ClearAllForwardings=yes -o ForwardAgent=no \
  -o IdentitiesOnly=yes -i ~/.ssh/files_admin admin@files.example.net true
```

* Resolution failure, refusal or timeout occurs before user authentication. Verify the resolved destination/port and any jump host; refusal and timeout are different symptoms.
* Host-key verification failure: inspect the exact host and port in [ssh-keygen](ssh-keygen.md). Do not proceed to login until the server's identity is verified.
* `Offering public key` shows an attempt; `Authenticated to` establishes success. `Permission denied (publickey)` points to user/key selection or [server authorization](sshd.md). A restricted SFTP-only account can authenticate yet reject `true`; test with [sftp](sftp.md).
* `ssh` normally returns the remote command's status, or 255 for an SSH error. Debug lines may identify users, addresses and local paths; share only the relevant redacted lines.

Local reference: `ssh(1)`, `ssh_config(5)`.
