# /etc/init.d/bpftune — OpenRC service wrapper

This packaged script is separate from the systemd unit. It names `supervise-daemon`, defines a `checkconf` action that invokes bpftune's active `-S` probe, and performs that check before start. Its default arguments include `-R -c /sys/fs/cgroup`; its defaults do not establish how systemd started the running process.

For a local ownership question, read the wrapper and `/etc/conf.d/bpftune`, then compare with `systemctl cat bpftune.service`. Do not invoke `checkconf`, start, or stop as an inspection shortcut. Use the [query client](bpftune.md) for an existing daemon.

Local sources: `/etc/init.d/bpftune`, `/etc/conf.d/bpftune`, `/usr/lib/systemd/system/bpftune.service`.
