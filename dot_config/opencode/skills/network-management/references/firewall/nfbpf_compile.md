# nfbpf_compile — compile a pcap expression for review

`nfbpf_compile RAW 'tcp'` compiles an expression locally and prints an instruction count followed by classic BPF tuples. This needs no live capture, elevated privilege or firewall change. Use it to check how a documented `xt_bpf` match was represented in an existing policy. It is distinct from [bpf_asm](../bpf/bpf_asm.md), which consumes assembly rather than a pcap expression.

The link-layer type is significant: `RAW` (the default) denotes an IP packet without an Ethernet header. Bytecode for an Ethernet capture need not describe the same test at an IP-layer hook. A zero process status indicates compilation succeeded, not that the expression has been attached, matched traffic, or is appropriate to the existing rule.

Local references: `man nfbpf_compile`, `man pcap-filter`, `man iptables-extensions` (bpf match).
