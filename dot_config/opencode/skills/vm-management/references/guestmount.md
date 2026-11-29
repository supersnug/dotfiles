# guestmount — expose a guest tree through FUSE

`libguestfs`, `man guestmount`. Use an empty user-owned mountpoint and a PID-file path inside a private temporary directory. The OS inspection form is:

```sh
guestmount --ro --format="$fmt" -a "$image" -i --pid-file "$pidfile" "$mountpoint"
findmnt --mountpoint "$mountpoint"
```

If `-i` fails, inspect partitions with `virt-filesystems` and use `-m DEVICE` for a known filesystem. File operations below `"$mountpoint"` access the guest through FUSE. Finish with [guestunmount](guestunmount.md); unmount and wait for the recorded process before reusing the image.
