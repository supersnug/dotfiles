# nl-qdisc-list

Inspect the packet scheduler on an interface without changing how it queues traffic:

```sh
nl-qdisc-list --dev=lo --stats
nl-qdisc-list --dev=lo --recursive
```

The first view includes available counters; the second shows attached traffic-control objects. A backlog is a current queue measurement, whereas drops accumulate. Compare the same qdisc handle across two samples before attributing recent loss to it. A simple `noqueue` device need not expose the same statistics or classes as a shaped egress device.
