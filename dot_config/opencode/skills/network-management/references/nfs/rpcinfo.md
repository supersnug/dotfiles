# rpcinfo — verify an expected RPC registration

On an NFSv3 server, check the local registry and make a procedure-zero call over the transport clients are supposed to use:

```sh
rpcinfo -s localhost
rpcinfo -T tcp localhost 100003 3
```

Program 100003 is NFS. “Ready and waiting” confirms a response to the null procedure, not mount or file permission. If NFS answers but v3 mounting fails, check mountd (program 100005) and export rules. If a local check succeeds but an authorized client's equivalent fails, compare routing and service firewall rules. See `rpcinfo(8)`.
