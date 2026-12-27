# vnstat — check recorded traffic totals for an interface

List the interfaces already recorded in the local database, then set `$ifname` to the one of interest:

```sh
vnstat --dbiflist
vnstat -i "$ifname" --hours 6
vnstat -i "$ifname" --days 7
```

Read the receive (`rx`), transmit (`tx`) and total volumes for each period. The current hour or day is incomplete; compare completed periods when looking for a change in usage. These are interface-counter statistics, with no packet contents or process attribution.

The queries read history collected by `vnstatd`. A missing interface or a gap means there is no usable record for that interval, not that traffic was zero. For current activity when there is no history, use [nload](nload.md). `man vnstat`.
