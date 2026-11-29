# qemu-nbd — export an image on a private NBD socket

For an offline image and a private directory, run `qemu-nbd --read-only --format="$fmt" --socket="$sock" "$image"` in the foreground. From another shell, `nbdinfo "nbd+unix:///?socket=$sock"` inspects the export. Use an absolute socket path without URI-special characters in this example.

This avoids a public TCP listener and does not require a host `/dev/nbdN` attachment. Without `--persistent` the server normally exits after the client disconnects. Verify it has released the image before reuse. Prefer `guestfish` for inspecting untrusted filesystems instead of exposing them to host kernel filesystem drivers. See `man qemu-nbd`.
