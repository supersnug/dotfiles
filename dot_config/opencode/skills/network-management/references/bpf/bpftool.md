# bpftool — attribute existing local BPF activity

Start by identifying the attachment affecting the application. A loaded program can exist without being attached to the interface or workload in question.

```sh
bpftool version
bpftool net show dev INTERFACE
bpftool link show
bpftool prog show id PROG_ID
bpftool map show id MAP_ID
```

Use an actual interface and current IDs from the preceding output. `net show dev` narrows the visible network attachments (including XDP and tc-related hooks). `link show` describes BPF link objects and their program IDs; a legacy attachment may have no corresponding BPF link object. `prog show` reports type, name/tag, load metadata and, when available, map IDs and processes holding references. `map show` reports type, key/value sizes and capacity **without** dumping data. Maximum entries is capacity, not a count of flows. Use `-j` for machine-readable snapshots. If an ID disappears between queries, take another attachment listing; IDs are not durable configuration keys.

For workload-specific traffic, `bpftool cgroup show CGROUP_PATH effective` includes inherited programs; check the cgroup actually containing the workload. `bpftool perf show` lists perf-event-based attachments. `net show` is scoped to supported kinds and the network namespace inspected: an empty result does not rule out cgroup filters, socket programs or lightweight tunnel actions. Correlate with service ownership and the interface/cgroup hook rather than inferring blocking behavior from a program name. An access error is not a negative inventory.

**Other dispatcher views:** `btf show` lists loaded BPF Type Format metadata; `btf dump file TRUSTED_BTF format raw` reads a type file and does not establish runtime attachment. `feature list_builtins prog_types` lists the types **known to the tool at build time**, unlike an active kernel capability probe. `struct_ops show` and `token show` list their respective kernel objects where supported. `gen` is for build artifacts and `iter` for iterator management; neither is needed to inspect network attachments. Avoid `batch` for a read-only investigation: operations depend on every line of its input.

Program run counts and time are optional kernel statistics; if present compare deltas over the same observation window. Missing stats do not imply zero runs. Keep map contents and program code out of a routine inventory; they are not needed to identify the local owner.

Local references: `bpftool help`, `bpftool net help`, `man bpftool-prog`, `man bpftool-link`, `man bpftool-map`, `man bpftool-cgroup`, `man bpftool-feature`.
