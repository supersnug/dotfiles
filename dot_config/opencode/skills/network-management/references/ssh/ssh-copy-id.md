# ssh-copy-id — authorize one public key

Verify the server's host identity and the target account first. Compare the intended key's fingerprint with `ssh-keygen -lf ~/.ssh/files_admin.pub`. An explicit `-i` prevents accidentally selecting keys from the agent.

```sh
ssh-copy-id -n -i ~/.ssh/files_admin.pub -p 2222 -o StrictHostKeyChecking=yes admin@files.example.net
```

`-n` previews the proposed key(s) without installing them; it can connect and authenticate. For an approved account change, repeat the same command without `-n`. The default destination is the remote user's `~/.ssh/authorized_keys`; a managed keys service or nondefault `AuthorizedKeysFile` can make this the wrong tool.

Keep the original working session. Verify via a fresh connection using only the intended identity, public-key authentication, and the same port (`ssh -S none -p 2222 -o IdentitiesOnly=yes -o PreferredAuthentications=publickey -i ~/.ssh/files_admin admin@files.example.net true`). A report that the key already exists is not proof that current server policy accepts it. To undo an installation, remove only the verified newly added public-key entry through the account's authorization mechanism.

Local reference: `ssh-copy-id(1)`, `sshd_config(5)`.
