# qemu-storage-daemon — serve block nodes without a guest CPU

`qemu-img` supplies the binary. Use it when a storage task specifically needs QEMU block nodes, exports or QMP-managed block jobs outside a running guest. For a simple read-only image export use `qemu-nbd` instead.

`qemu-storage-daemon --help` lists this build's `--blockdev`, `--nbd-server`, `--export` and `--chardev` options. Build the graph in dependency order (file node, format node, server, named export); specify the format, set the source read-only, keep the export non-writable, and use a private Unix socket. Verify the export name, size and read-only flag with `nbdinfo`. Stop clients and wait for jobs to finish before shutting down the daemon. See `man qemu-storage-daemon`.
