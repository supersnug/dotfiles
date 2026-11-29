# smbclient — verify direct access to a known share

This userspace client does not need a Linux mount. From the affected login, verify the exact share and one expected file with a current Kerberos ticket:

```sh
smbclient //files.example.org/projects --use-kerberos=required --client-protection=encrypt -c 'allinfo health.txt'
```

A successful metadata query establishes share connection and object visibility; it does not establish write access. A bad network name points to the share name. A logon failure points to credentials, name or realm. An access denial after connection can be object-specific. For interactive password authentication under site policy, omit `-c` and the Kerberos requirement, specify only the username with `-U`, and answer the client's password prompt locally. See `smbclient(1)`.
