# Netlink utilities (`libnl`)

The installed `libnl 3.12.0-1.1` package provides **48 distinct `/usr/bin` executables; no symlink or hard-link aliases**. Each has a page below. `nl-qdisc-list(8)` and `nl-qdisc-delete(8)` refer to the shared `nl-qdisc-add(8)` manual; the commands themselves are separate binaries. The names in `/etc/libnl/classid` and `/etc/libnl/pktloc` are data aliases, not commands.

Read kernel data in the namespace where the problem occurs. In examples, `lo` and `127.0.0.1` are loopback; shell variables such as `$dev`, `$parent` and `$prefix` stand for locally confirmed targets. A list command previews a selector, but does not reserve its match for a later change. Recheck identity before applying an authorized mutation, and use the [main skill's privilege procedure](../../SKILL.md#authentication).

| Task | Utilities |
|---|---|
| Discover kernel families and inspect Netlink itself | [genl-ctrl-list](genl-ctrl-list.md), [nl-list-caches](nl-list-caches.md), [nl-list-sockets](nl-list-sockets.md) |
| Inspect application sockets | [idiag-socket-details](idiag-socket-details.md) |
| Identify links, read counters and observe changes | [nl-link-list](nl-link-list.md), [nl-link-stats](nl-link-stats.md), [nl-link-name2ifindex](nl-link-name2ifindex.md), [nl-link-ifindex2name](nl-link-ifindex2name.md), [nl-monitor](nl-monitor.md) |
| Change a link or bond membership | [nl-link-set](nl-link-set.md), [nl-link-enslave](nl-link-enslave.md), [nl-link-release](nl-link-release.md) |
| Inspect and manage interface addresses; resolve an address | [nl-addr-list](nl-addr-list.md), [nl-addr-add](nl-addr-add.md), [nl-addr-delete](nl-addr-delete.md), [nl-util-addr](nl-util-addr.md) |
| Inspect neighbour tables and mappings | [nl-neightbl-list](nl-neightbl-list.md), [nl-neigh-list](nl-neigh-list.md), [nl-neigh-add](nl-neigh-add.md), [nl-neigh-delete](nl-neigh-delete.md) |
| Inspect route decisions, tables, rules and nexthops | [nl-route-get](nl-route-get.md), [nl-fib-lookup](nl-fib-lookup.md), [nl-route-list](nl-route-list.md), [nl-rule-list](nl-rule-list.md), [nl-nh-list](nl-nh-list.md) |
| Change a route | [nl-route-add](nl-route-add.md), [nl-route-delete](nl-route-delete.md) |
| Inspect the scheduling tree or manage queueing disciplines | [nl-tctree-list](nl-tctree-list.md), [nl-qdisc-list](nl-qdisc-list.md), [nl-qdisc-add](nl-qdisc-add.md), [nl-qdisc-delete](nl-qdisc-delete.md) |
| Resolve class handles and manage scheduling classes | [nl-classid-lookup](nl-classid-lookup.md), [nl-class-list](nl-class-list.md), [nl-class-add](nl-class-add.md), [nl-class-delete](nl-class-delete.md) |
| Inspect field definitions and manage classifiers | [nl-pktloc-lookup](nl-pktloc-lookup.md), [nl-cls-list](nl-cls-list.md), [nl-cls-add](nl-cls-add.md), [nl-cls-delete](nl-cls-delete.md) |
| Inspect conntrack state, expectations and notifications | [nf-ct-list](nf-ct-list.md), [nf-exp-list](nf-exp-list.md), [nf-ct-events](nf-ct-events.md), [nf-monitor](nf-monitor.md) |
| Restore conntrack state or manage an expectation | [nf-ct-add](nf-ct-add.md), [nf-exp-add](nf-exp-add.md), [nf-exp-delete](nf-exp-delete.md) |
| Identify Netfilter logging and queue consumers | [nf-log](nf-log.md), [nf-queue](nf-queue.md) |

**Sources:** `pacman -Ql libnl`, the installed programs' usage text, the package's section 8 manuals, `/etc/libnl/{classid,pktloc}`, and the [matching libnl 3.12.0 CLI sources](https://github.com/thom311/libnl/tree/libnl3_12_0/src). Do not assume `--help` works for positional or event tools; individual pages give their safe discovery paths.
