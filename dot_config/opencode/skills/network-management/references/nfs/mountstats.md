# mountstats — inspect one client's per-mount RPC counters

Run in the same mount namespace as the application. Compare RPC operations and transport details for its exact mount:

```sh
mountstats --rpc /mnt/projects
mountstats --xprt /mnt/projects
```

For deltas around a known read, save `cat /proc/self/mountstats` to a private file before the read and pass that file to `mountstats --since FILE /mnt/projects` afterwards. Use the same uninterrupted mount; a remount changes the counter baseline. These are kernel-client statistics, so userspace libnfs activity will not appear. See `mountstats(8)`.
