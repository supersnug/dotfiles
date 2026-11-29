# vde_over_ns — recognize a legacy DNS-based VDE transport

`vde_over_ns` is a legacy specialized VDE transport that encodes frames in DNS exchanges. Its presence in `vde2` does not mean the host uses it for DNS resolution or that any transport is active. It is not a resolver diagnostic.

Inventory locally with `pacman -Qo /usr/bin/vde_over_ns`, `pacman -Q vde2`, and `ps -C vde_over_ns -o pid,ppid,user,comm`. For an existing process, use its parent/service and any matching local VDE attachment to identify the owner. Record the component and build for compatibility review; no DNS queries, packet inspection, configuration changes or endpoint startup are needed. The package's manual is `vde_over_ns(1)`.
