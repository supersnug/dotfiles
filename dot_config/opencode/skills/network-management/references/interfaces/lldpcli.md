# lldpcli — identify the switch port advertised on a local link

On a host with [lldpd](lldpd.md) already running, select the physical interface and read its neighbor cache. These commands query the local daemon without soliciting a new advertisement:

```sh
lldpcli show neighbors ports "$ifname" details
lldpcli show statistics ports "$ifname"
lldpcli watch ports "$ifname" summary limit 1
```

Read the remote chassis and port ID together; the port description is the neighbor's own label. Report only the fields needed. Compare receive counters over an advertisement interval if no neighbor appears. An entry ages out when advertisements stop; an empty list does not establish that the cable is unplugged. The watch reports the next change, not the current state, and may wait indefinitely; interrupt it when the observation window ends.

If the control socket is unavailable, check the daemon or NetworkManager's LLDP view as described in [lldpd](lldpd.md). `lldpctl "$ifname"` is the package's compatibility view of detailed neighbors. `man lldpcli`.
