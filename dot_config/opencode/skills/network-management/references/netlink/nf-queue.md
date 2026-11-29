# nf-queue

`nf-queue` is a Netfilter queue **consumer**, not a passive status command: normal operation binds a queue and sends an accept verdict for messages it handles. To read the installed usage without becoming a consumer:

```sh
nf-queue -h
```

Status 2 is normal for this usage display. For a read-only health check of an existing local queue, read `/proc/net/netfilter/nfnetlink_queue` if available. The first column is the queue number, the third is current queue depth, and the sixth and seventh are queue and userspace-delivery drop counters. Compare two samples of the same binding; rising drops merit checking the existing consumer's service logs. A missing file or access denial does not show a zero backlog.
