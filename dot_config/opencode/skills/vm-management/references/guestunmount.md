# guestunmount — release a guestmount FUSE mount

Read the PID recorded by `guestmount --pid-file` **before** unmount. Leave the mounted directory in all shells and close readers. Run `guestunmount "$mountpoint"`, then check `findmnt --mountpoint "$mountpoint"` no longer finds a mount. If busy, find remaining users with `fuser -vm "$mountpoint"` and close the relevant handles.

The FUSE mount can disappear before the guestmount worker has finished cleaning up. Wait for that recorded process to exit before copying, starting or writing the disk. `man guestmount` documents this race; `man guestunmount` also documents file-descriptor-monitored cleanup for scripts.
