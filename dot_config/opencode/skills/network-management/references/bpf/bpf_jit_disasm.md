# bpf_jit_disasm — read a previously recorded JIT diagnostic

For an existing authorized support artifact, `bpf_jit_disasm -f SAVED_JIT_LOG` reads the recorded image dump and prints disassembly to stdout. Supply the file explicitly: the default input is the kernel log. `-o` adds opcode bytes to the display; `-O FILE` writes a binary image instead and is unnecessary for identifying an artifact.

The tool seeks a recognizable JIT image in its input; a pcap, ELF object, normal service journal or ordinary listing of loaded BPF programs is not such a dump. “No JIT image found” describes the supplied evidence, not whether BPF/JIT is active. Use [bpftool](bpftool.md) for attachment metadata instead of enabling kernel debug logging to manufacture a dump. Keep architecture-specific diagnostic output local.

Local source: `/usr/bin/bpf_jit_disasm -h` usage from package `bpf`.
