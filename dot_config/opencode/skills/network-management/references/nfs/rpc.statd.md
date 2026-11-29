# rpc.statd — receive peer reboot notices for NFSv3 locking

NFSv3 clients and servers using the network lock manager need to know when a peer rebooted. `rpc.statd` records monitored peers and informs the kernel lock manager when a notice arrives.

```sh
systemctl show rpc-statd.service -p ActiveState -p Result
rpcinfo -s localhost
```

Look for the `status` RPC service (100024) on a host expected to use it. After a reboot-related lock problem, also check [sm-notify](sm-notify.md) at the rebooted end and whether peer names resolve consistently. NFSv4 has its own locking and recovery; disabling v3 locking changes application semantics. See `rpc.statd(8)`.
