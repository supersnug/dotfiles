# rtstat — IPv4 routing statistics compatibility view

`rtstat -c 3 -i 1` selects `rt_cache` through the invocation name of the shared `lnstat` binary. It samples aggregate kernel routing counters at one-second intervals. Long column names wrap in the header; `lnstat -d` lists the full keys.

Older routing-cache fields may remain zero on modern kernels. A rise in `in_no_route` merits checking [the route and policy rules](ip.md) for the affected namespace and destination. An aggregate event cannot identify the missing prefix. For just that field use `lnstat -c 3 -i 1 -k rt_cache:in_no_route`. `man rtstat` is the common `lnstat(8)` manual.
