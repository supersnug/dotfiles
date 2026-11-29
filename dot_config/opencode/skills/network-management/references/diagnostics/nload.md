# nload — watch existing traffic without generating load

```sh
nload -t 1000 -a 30 -u m enp1s0
nload -m -t 1000 lo enp1s0
```

Use an actual interface from `ip -br link`. `-t` is refresh interval in **milliseconds**; `-a` sets the averaging window in **seconds**; lowercase `-u m` means Mbit/s and uppercase `-u M` means MByte/s. `-m` shows multiple devices together without the graphs. Press `q` to exit.

Compare incoming/outgoing *current* rate with the averaged rate and totals. A burst on a virtual interface and its lower link can represent the same bytes counted at two layers. The graph's vertical scale is a display setting, not a negotiated link rate. Low observed throughput shows light traffic or a bottleneck somewhere; this meter doesn't generate a benchmark or attribute bytes to a process. For a noninteractive snapshot see [ifstat](../iproute/ifstat.md). `man nload`.
