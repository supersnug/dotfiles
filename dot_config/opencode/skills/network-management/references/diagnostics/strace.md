# strace — see which socket operation failed in a local command

Trace a short-lived diagnostic you own when its error hides the failing system call. For a specified loopback service (substitute its known port):

```sh
strace -e trace=socket,connect,getsockopt nc -4 -nz -w 2 127.0.0.1 5432
```

This starts one local client and restricts stderr to the listed calls. `socket(AF_INET, SOCK_STREAM, …)` establishes family and transport. `connect(...)= -1 EINPROGRESS` is normal for a nonblocking connection; look for the later `getsockopt(... SO_ERROR ...)` result. `ECONNREFUSED` points toward a missing listener or an explicit reject; compare against `ss -lnt` in that namespace. An immediate `EACCES`/`EPERM` is a permission or policy result, not a remote timeout.

This filter omits payload-bearing reads and writes. Trace results describe just that invocation and can affect timing. `man strace` documents `-e trace=...` and the network syscall group.
