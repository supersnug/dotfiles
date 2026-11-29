# bpf_dbg — inspect a classic filter against a saved capture

Use the interactive debugger as an ordinary user for a **trusted existing** filter and a short approved, sanitized pcap. It is for classic BPF packet-filter behavior in a recorded input, not a live network attachment viewer. It can read `~/.bpf_dbg_init` and use a history file; avoid sensitive paths or input in saved history.

At its prompt, `load bpf CODE` expects count-prefixed numeric tuples (for example the one-instruction fixture from [bpf_asm](bpf_asm.md)); `load pcap FILE` selects a local capture. `select 1` refers to the first packet. `disassemble` shows the interpreted filter and `step` advances its state; use `quit` when finished. A return of zero rejects that sample in capture-filter terms. Do not infer anything about traffic absent from the file. Inspect selected metadata rather than sharing raw packet dumps.

If the file is rejected, check whether it is classic pcap rather than another capture format, the link-layer type, and whether the captured bytes were truncated. Invalid numeric code or unsupported extensions are filter/tool errors. Do not elevate this interactive program to investigate an error.

Local source: `/usr/bin/bpf_dbg` from package `bpf`, including its interactive command names and load syntax.
