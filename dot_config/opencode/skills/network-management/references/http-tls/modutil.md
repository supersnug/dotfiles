# modutil — inspect the modules registered in an NSS profile

```sh
modutil -list -dbdir sql:/path/to/existing-nssdb
```

Use the actual profile directory containing `pkcs11.txt` and `cert9.db` for a modern SQL store. Read the displayed module names, slot counts and token availability. `modutil -list 'MODULE NAME' -dbdir sql:/path/to/existing-nssdb` narrows the view. An internal NSS software token and an external smart-card provider are different modules.

If [p11-kit](p11-kit.md) can see a provider but the application cannot, check which backend/database that application loads. A missing module is not a certificate-chain error. Restrict inspection to known, managed profiles: loading a registered provider can load native code. Module registration, removal and changes to FIPS mode are separate state-changing operations.

Local reference: `modutil(1)`.
