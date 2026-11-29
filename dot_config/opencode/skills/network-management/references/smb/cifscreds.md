# cifscreds — supply credentials for a multiuser mount

On a `multiuser` CIFS mount using password-based session authentication, the kernel needs each user's credentials. In the affected user's login session, add a short-lived entry for the exact server:

```sh
cifscreds add -t 900 files.example.org
stat /mnt/projects/health.txt
```

Enter the password at the local prompt. Do not elevate: the session keyring belongs to the user. `update` replaces a stored credential; `cifscreds clear files.example.org` removes that host's entry when the test is over. Clearing a key does not by itself prove an existing SMB session was disconnected. For Kerberos mounts check the ticket and [cifs.upcall](cifs.upcall.md) instead. See `cifscreds(1)`.
