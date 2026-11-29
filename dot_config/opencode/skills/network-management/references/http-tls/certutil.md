# certutil — verify an application's NSS trust database

Start with the **existing application database** selected by the affected service/user, not an arbitrary browser profile. For a modern database directory containing `cert9.db`:

```sh
certutil -L -d sql:/path/to/existing-nssdb
certutil -L -d sql:/path/to/existing-nssdb -n 'Service CA'
certutil -V -d sql:/path/to/existing-nssdb -n 'Service leaf' -u V
```

The listing shows nicknames and trust attributes; the columns are SSL, email and object signing. A listed certificate is not necessarily a trusted CA. The last command checks an **already stored** certificate for SSL server usage; it does not connect to a hostname or perform an HTTPS name check. Check the public SANs and the real application's hostname separately.

`SEC_ERROR_BAD_DATABASE` can mean the wrong path, format (`dbm:` for legacy stores) or permissions. Identify the application's actual store before considering an initialization or import; a new empty database can mask the original problem.

Local reference: `certutil(1)` from `nss`.
