# teamdctl — query a running team's selection and link watcher

```sh
teamdctl "$team" state view
teamdctl "$team" config dump actual
teamdctl "$team" port config dump "$port"
```

Use the team's actual interface name for `team`, not a NetworkManager profile UUID. `state view` describes the runner, monitored ports and, where applicable, active port; select a listed member for the third query. A team's membership, the link watcher's result and the runner's active selection are three different observations.

Compare a failing port with `ethtool "$port"` and kernel statistics. If `teamdctl` cannot reach a control endpoint, verify the instance and access to its local socket before assuming the NIC failed. `port remove` changes running membership and may drop traffic; reconcile intended changes through the configuration owner and verify after reactivation. `man teamdctl`.
