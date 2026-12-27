# traceroute — trace one path to an owned peer

Set `$peer_ip` to a known numeric IPv4 address on your own network; `127.0.0.1` exercises only the local stack.

```sh
traceroute -4 -n -m 8 -q 1 -w 1 "$peer_ip"
```

Linux traceroute sends UDP probes with increasing TTL. This example skips reverse DNS, tries at most eight hops, sends one probe per hop and waits up to one second for each reply. A numbered row identifies a responding address and the round-trip time to it, not the delay of that individual link.

`*` means no reply arrived in time. If a later hop answers, probes still made it farther; if the trace ends at hop eight, the destination may be beyond the chosen limit. For the kernel's route choice without sending probes, use [ip route get](../iproute/ip.md). `man traceroute`.
