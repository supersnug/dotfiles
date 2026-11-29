# ibv_asyncwatch — observe future local verbs events

For an existing RDMA adapter, `ibv_asyncwatch -d mlx5_0` waits for asynchronous events forwarded to userspace. Use the actual adapter from [ibv_devices](ibv_devices.md); Ctrl-C stops observation. Without `-d` the program chooses the first device, which may be unrelated to the issue.

Correlate port events with [ibstat](ibstat.md) or [rdma link](../iproute/rdma.md) snapshots and the failing application's timestamp. A quiet watch does not show events that happened before it started and is not a throughput measure. `man ibv_asyncwatch`.
