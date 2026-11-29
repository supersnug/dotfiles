# tc — locate the queue, class or filter that counted a packet

Use [ip route get](ip.md) to identify the actual egress device. A bridge, VLAN device and its lower device may each have their own attachment points. Substitute that device for `enp1s0`.

```sh
tc -s -d qdisc show dev enp1s0
tc -s class show dev enp1s0
tc -s filter show dev enp1s0 root
tc -s filter show dev enp1s0 ingress
tc -s filter show dev enp1s0 egress
```

* **Start at `root`.** Read the qdisc kind, `handle` (e.g. `1:`) and parent. `mq` fans out over hardware transmit queues; inspect the leaf qdiscs, not just its summary. `noqueue` often describes a virtual interface without a software transmit queue at that point.
* **Follow the class.** A classful qdisc such as HTB has class IDs (`1:10`) which can own leaves. `tc -s filter show dev enp1s0 parent 1:` inspects classification at a discovered handle. A classless qdisc such as `fq_codel` need not have any class rows.
* **Read filters at the right hook.** `clsact` provides ingress and egress hooks; its egress filters are not the root scheduler's filters. If the attachment shows a shared block number, query that exact block with `tc -s filter show block 42`. Check filter preference, match/action and whether counters are available in hardware or software.
* **Sample during the delay.** `backlog` is queued bytes/packets *now*; `dropped`, `overlimits` and `requeues` accumulate. Overlimits can be a shaper deliberately deferring traffic, not lost packets. Compare increments against bytes/packets sent at the same attachment. A rising leaf backlog with stable link counters directs attention to scheduling or offered load. Counters on parents and children can include the same packets; do not sum the tree.

`tc -j -s qdisc show dev enp1s0` yields structured statistics. If all queues look idle, verify the namespace, hardware offload and egress path, and compare [socket queues](ss.md). Reading these objects doesn't require replacing a qdisc; replacing the root can discard a working hierarchy. References: `man tc` and the installed discipline manual, e.g. `man tc-htb` or `man tc-fq_codel`.
