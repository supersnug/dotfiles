# mount.smb3 — require the SMB3 filesystem type

Although a symlink to `mount.cifs`, this helper passes `smb3` as the filesystem type and accepts only SMB3-family connections. Use `mount -t smb3` when this protocol boundary is required; `seal` additionally requests transport encryption.

```sh
klist -s && /usr/bin/pkexec --disable-internal-agent /usr/bin/mount -t smb3 //files.example.org/projects /mnt/projects -o "ro,seal,sec=krb5,cruid=$(id -u)"
findmnt -M /mnt/projects -o SOURCE,FSTYPE,OPTIONS
```

Use an existing empty mountpoint and inspect the negotiated `vers=` value. A kernel without the `smb3` filesystem type or a server lacking compatible SMB3 encryption cannot satisfy this request. Confirm capabilities rather than enabling SMB1. See `mount.smb3(8)` and [mount.cifs](mount.cifs.md) for teardown.
