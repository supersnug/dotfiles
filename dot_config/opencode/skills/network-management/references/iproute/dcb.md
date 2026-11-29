# dcb — read NIC priority mapping and pause counters

```sh
dcb app show dev enp1s0
dcb ets show dev enp1s0
dcb -s pfc show dev enp1s0
```

On a Data Center Bridging interface, the application table maps selectors to priorities. ETS (Enhanced Transmission Selection) maps priorities to traffic classes and describes scheduling; PFC (Priority-based Flow Control) controls pausing by priority. Follow a workload's actual priority across those maps. A counter increasing in one priority's pause `requests` or `indications` helps distinguish sent and received flow-control activity from general packet loss.

Support depends on the driver and NIC. `Operation not supported` on an ordinary desktop adapter does not mean a misconfigured DCB network. If access is denied on a DCB-capable adapter, limit any approved elevation to the specific read, e.g. `/usr/bin/pkexec --disable-internal-agent /usr/bin/dcb -s pfc show dev enp1s0`. See `man dcb-app`, `man dcb-ets`, `man dcb-pfc`.
