# bpf_asm — assemble classic BPF locally

This reads classic packet-filter assembly and prints the numeric instruction count and comma-separated instruction tuples. To recognize the representation using a one-instruction fixture:

```sh
printf 'ret #0\n' | bpf_asm
```

The installed build prints `1,6 0 0 0,`: one return-immediate instruction, returning zero. With classic capture filters, zero means no bytes selected. Compiling it changes no socket, capture or kernel rule. A syntax error with a line number is an input error; don't pass the partial output to another tool.

Use this representation to compare an existing, trusted filter with a saved specification. It is not a libbpf ELF object or a file for `bpftool prog show`. For a *pcap expression* rather than assembly, see [nfbpf_compile](../firewall/nfbpf_compile.md).

Local source: `bpf` package `/usr/bin/bpf_asm`, checked with the stdin fixture above.
