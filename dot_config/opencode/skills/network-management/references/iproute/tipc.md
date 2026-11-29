# tipc — distinguish cluster transport from service publication

```sh
tipc bearer list
tipc link list
tipc link statistics show
tipc nametable show
```

TIPC bearers carry cluster traffic; links connect peer nodes over those bearers. The name table records published service types/instance ranges and where they live. If a known service is missing, check whether the relevant link is up before interpreting a missing remote publication. An active link without the desired publication points toward the application's registration instead.

These are local kernel views. A missing TIPC generic netlink family or no configured bearers is unsurprising on a workstation. Do not enable a bearer just to inspect the host. See `man tipc-bearer`, `man tipc-link`, `man tipc-nametable`.
