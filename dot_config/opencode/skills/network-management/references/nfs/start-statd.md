# start-statd — serialize startup for locking mounts

The installed shell helper is called by the mount machinery when statd appears absent. It locks `/run/rpc.statd.lock`, checks the recorded PID, and on systemd hosts tries `rpc-statd.service` first. It is a launcher, not a protocol daemon or status command.

```sh
cat /usr/bin/start-statd
systemctl show rpc-statd.service -p ActiveState -p Result
```

If a v3 client reports that statd is required, inspect the unit's failure and local rpcbind availability. Do not invoke the helper as a test: it can start the service and add a runtime dependency. For the component it starts, see [rpc.statd](rpc.statd.md).
