# netshaper — query a hardware shaping handle

```sh
netshaper show dev enp1s0 handle scope netdev
netshaper show dev enp1s0 handle scope queue id 0
```

The handle has a **scope**: whole `netdev`, numbered hardware `queue`, or intermediate scheduling `node`. Use the interface and queue in question. Look for `bw-min`, `bw-max`, priority, weight and parent attributes. A device-wide limit and a per-queue limit affect different traffic populations.

An absent handle need not be a configured cap of zero. Distinguish nonexistent handle, unsupported driver/family and insufficient privileges from actual configured rates. Compare with [tc](tc.md) for the kernel qdisc/class tree; the two interfaces describe different shaping layers. `man netshaper`.
