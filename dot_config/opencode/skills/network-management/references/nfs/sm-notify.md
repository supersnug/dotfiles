# sm-notify — announce a reboot to recorded lock peers

This sending half of NFSv3 status monitoring runs after a local reboot. Its counterpart on the remote peer is `rpc.statd`. Check how the notifier ran during the boot in question:

```sh
systemctl cat rpc-statd-notify.service
journalctl -b -u rpc-statd-notify.service --no-pager -n 20
```

The unit can remain active after the command exits. A unit success alone does not establish that a specific peer received the notice; compare peer name resolution, reachability and that peer's statd status. Forcing another notification is not a readiness check and can affect lock recovery. See `sm-notify(8)`.
