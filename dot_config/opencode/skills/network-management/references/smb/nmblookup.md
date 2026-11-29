# nmblookup — verify a NetBIOS record with a known WINS server

For a legacy service that still depends on WINS, query only the configured WINS address and the affected NetBIOS name. Replace the documentation address and example name:

```sh
nmblookup -U 192.0.2.53 --recursion FILESERVER
```

`-U` selects unicast instead of local broadcast; recursion requests a WINS database lookup. Compare the returned address with the service owner's expected address. For SMB by DNS name, check `getent ahosts files.example.org` instead. A missing NetBIOS registration does not establish that modern SMB over TCP 445 is down. See `nmblookup(1)`.
