# mount.cifs — attach a share using the kernel SMB client

Use a server-published UNC and an empty local mountpoint. For a Kerberos-enabled service, run from the affected login; shell expansion selects that user's UID before the privileged mount:

```sh
klist -s && /usr/bin/pkexec --disable-internal-agent /usr/bin/mount -t cifs //files.example.org/projects /mnt/projects -o "ro,sec=krb5,cruid=$(id -u),vers=3.1.1,seal"
findmnt -M /mnt/projects -o TARGET,SOURCE,FSTYPE,OPTIONS
```

`cruid` selects the credential-cache owner; it does not set the remote ACL. This example requires SMB 3.1.1 and encryption. Read a known file as the user and check [cifs.upcall](cifs.upcall.md) if credentials were not found. Release the test mount with `/usr/bin/pkexec --disable-internal-agent /usr/bin/umount /mnt/projects` after closing open files. See `mount.cifs(8)`.
