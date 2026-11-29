# bond2team — translate legacy bonding options offline

`bond2team` converts network-scripts bonding configuration into a candidate team configuration. On CachyOS, do not assume the legacy `/etc/sysconfig/network-scripts` source directory exists. For a comparison that needs no active bond, e.g.:

```sh
bond2team --bonding_opts "mode=1 miimon=100" --json --stdout
```

Inspect the runner and link watcher in the output. For an imported legacy configuration, use `--configdir` and `--master` to select the actual source. `--stdout` keeps the result for review. Translation is not cutover: device names, switch configuration, routes and firewall associations may also depend on the original bond. Avoid introducing a team just because a bond exists. `bond2team --examples`, `man bond2team`.
