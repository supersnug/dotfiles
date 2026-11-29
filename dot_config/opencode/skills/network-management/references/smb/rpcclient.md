# rpcclient — verify one server-management RPC endpoint

This is Microsoft's DCE/RPC client, distinct from NFS `rpcinfo`. To diagnose the server-service endpoint on a known managed SMB host using your existing Kerberos identity:

```sh
rpcclient files.example.org --use-kerberos=required --client-protection=encrypt -c 'srvinfo'
```

A response shows that the server-information call completed. It does not prove access to a file share. Conversely, a server policy may restrict this management call while normal shares work. Use a targeted [smbclient](smbclient.md) file check for the latter case rather than widening RPC rights. See `rpcclient(1)`.
