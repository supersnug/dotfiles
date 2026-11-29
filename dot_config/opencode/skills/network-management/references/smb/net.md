# net — verify a Samba member's domain join

On a Samba Active Directory member, `ads testjoin` verifies the existing machine trust. Local access to the member's protected machine secret is required; the check does not take a domain password argument:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/net ads testjoin
```

`Join is OK` verifies the machine relationship, not a user's right to a particular share. On failure, check the configured realm, domain DNS and time before considering a join operation. On success, test the actual user with [smbclient](smbclient.md). `net ads join` and `leave` change membership and are not verification commands. See `net(8)`.
