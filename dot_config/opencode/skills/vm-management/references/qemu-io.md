# qemu-io — exercise the block layer

Use this `qemu-img` package sibling for targeted block I/O diagnostics on a stable image. `qemu-io -r -f "$fmt" -c 'read 0 512' "$image"` reads the first sector and reports transfer status without dumping it. A successful read does not validate the partition table or filesystem.

Use `qemu-io -c help` for this build's subcommands. `write`, `discard` and write-pattern tests alter disk data; only use them on a deliberately disposable test disk. Normal format conversion belongs in `qemu-img`.
