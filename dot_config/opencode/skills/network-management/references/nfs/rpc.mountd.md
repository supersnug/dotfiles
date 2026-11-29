# rpc.mountd — answer MOUNT requests and kernel export lookups

On a general NFS server this daemon authorizes v2/v3 MOUNT requests against the client's address and requested path. It also supplies export permissions to the kernel. For a v3 mount refusal on your server:

```sh
systemctl show nfs-mountd.service -p ActiveState -p Result
rpcinfo -T tcp localhost 100005 3
/usr/bin/pkexec --disable-internal-agent /usr/bin/exportfs -s
```

A reply from program 100005 confirms the protocol is answering, not that the client's address matches a rule. Check the actual source address and path. NFSv4 performs mounts within NFS itself, so `rmtab` cannot establish v4 usage. See `rpc.mountd(8)` and [nfsv4.exportd](nfsv4.exportd.md).
