# BPF tools for local network observability

| Local task | Tool |
|---|---|
| Identify an existing program, attachment, map or BTF type | [bpftool](bpftool.md) — dispatcher for `prog`, `net`, `link`, `map`, `cgroup`, `perf`, `btf`, `feature`, `token`, `struct_ops`, `iter`, `gen`; `show` and `list` are synonyms where documented |
| Attribute changes in network tunables to a running daemon | [bpftune](bpftune.md) — local query client and auto-tuning daemon share one executable |
| Review an existing classic packet-filter expression | [nfbpf_compile](../firewall/nfbpf_compile.md) in `iptables`, or [bpf_asm](bpf_asm.md) for classic BPF assembly |
| Check a classic filter against an approved offline capture | [bpf_dbg](bpf_dbg.md) |
| Identify a recorded JIT image from an existing diagnostic log | [bpf_jit_disasm](bpf_jit_disasm.md) |

`pacman -Ql bpf bpftune-git` identifies four standalone binaries from `bpf` and one from `bpftune-git`. There are no other `/usr/bin` aliases for these five. `libbpf` and `libxdp` are libraries rather than equivalent command-line programs. A package, plugin file or BTF definition being installed does not mean a program is active.

**Additional packaged integration entry points** (not CLI aliases): [OpenRC bpftune script](bpftune-openrc.md), [pmdabpftune.python](pmdabpftune.md), PCP [Install](bpftune-pmda-install.md) and [Remove](bpftune-pmda-remove.md). Plugin names and unit details are on the [bpftune page](bpftune.md).

Use read-only metadata or trusted offline inputs. A permissions failure is an unknown result; it is not a reason to change kernel settings. Follow the skill's exact-command root procedure only for an authorized inspection: `/usr/bin/pkexec --disable-internal-agent /usr/bin/TOOL` followed by the reviewed arguments. Do not elevate an interactive debugger or shell.
