# sftp — inspect the remote filesystem view

For an existing host trust record and noninteractive account authentication, list one directory without transferring files:

```sh
sftp -b - -P 2222 -o StrictHostKeyChecking=yes admin@files.example.net <<'SFTP'
pwd
ls -l /reports
bye
SFTP
```

`-b -` reads batch commands from stdin; failure of an `ls` aborts the batch. `pwd` and `ls` are remote; `lpwd` and `lls` are local. `get` writes locally; `put` writes remotely. In interactive mode, `help` lists commands and `bye` disconnects.

If authentication succeeds but the subsystem fails to open, see [sftp-server](sftp-server.md). If `pwd` works but a path is absent, confirm the account's SFTP root and permissions: a chroot may intentionally expose `/reports` instead of the host path `/srv/sftp/reports`. When noninteractive login fails but interactive login works, check key availability and whether the policy requires an additional interactive factor.

Local reference: `sftp(1)`, `sftp-server(8)`.
