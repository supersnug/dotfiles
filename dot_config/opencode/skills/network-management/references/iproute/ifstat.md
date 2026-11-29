# ifstat — per-interface traffic and error totals

```sh
ifstat -asz lo
ifstat -asez enp1s0
ifstat -asj enp1s0
```

This is the **iproute2** `ifstat`. By default it reports increments since its history file was updated. `-a` ignores that history and `-s` leaves the baseline alone; together they let two independent readers compare absolute snapshots. `-z` includes idle rows, `-e` selects errors and `-j` produces JSON. Use a real device name from `ip -br link`.

Rising packet counts tell you a link is carrying traffic but not which process produced it. If error/drop counters climb across the same interval, compare `ip -s link show dev enp1s0` and [tc](tc.md) before attributing them to a full socket queue. `man ifstat` documents `IFSTAT_HISTORY`.
