# nfs-cat — read a known file without mounting

`nfs-cat` writes the remote contents to standard output. To verify that a service marker can actually be read without printing it, run as the intended user:

```sh
nfs-cat nfs://files.example.org/projects/health.txt > /dev/null
```

Check the exit status. Success exercises file reads beyond a metadata lookup; it does not verify the bytes against a known value. Failure on a readable-looking file warrants checking parent traversal, export flavor and whether this userspace connection uses the same identity as the kernel mount. Use a non-sensitive fixture. See `nfs-cat(1)`.
