# scp — copy a named file over SSH

For an authorized download, use a fresh local destination and an exact remote path:

```sh
scp -P 2222 -o StrictHostKeyChecking=yes \
  admin@files.example.net:/srv/reports/status.txt ./status.received.txt
```

The source comes first and the destination second; reversing them writes to the server. `-P` is the port; lowercase `-p` preserves times and modes. Existing destination files can be overwritten. Exit status zero indicates transfer success; compare an independently supplied digest when integrity of a particular artifact matters.

Modern `scp` uses SFTP by default. If login works but the transfer reports a failed subsystem request, try [sftp](sftp.md) and inspect [server configuration](sftp-server.md). If the subsystem works, check the pathname as seen *inside* any chroot and destination write permission. Prefer correcting that problem to forcing the legacy remote-shell protocol.

Local reference: `scp(1)`.
