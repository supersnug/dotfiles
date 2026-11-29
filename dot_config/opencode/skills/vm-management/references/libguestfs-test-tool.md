# libguestfs-test-tool — separate appliance failures from image failures

Run `libguestfs-test-tool` as the affected user. It creates a scratch disk, launches the appliance and exercises it without attaching the user's guest. Look for `===== TEST FINISHED OK =====` and the selected hypervisor. An application's failure after a pass points toward its input, options or different execution environment, not necessarily a broken appliance.

On failure inspect the **first** QEMU/supermin error, temporary-directory free space, kernel readability and `/dev/kvm` access. Use `man libguestfs-test-tool` for timeout and backend diagnostics. Its verbose log includes local paths and environment details; extract the relevant error instead of publishing the entire log.
