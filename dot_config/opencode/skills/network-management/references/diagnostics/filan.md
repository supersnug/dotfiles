# filan — inspect the descriptors a local helper inherits

```sh
filan -S -n3
printf 'sample\n' | filan -S -i0
```

The first invocation inspects its own descriptors 0 through 2. The second examines just stdin after a pipeline; expect a pipe instead of a terminal. The descriptor number follows `-i` directly. `-S` gives a compact type/path/address view. If stdin was expected to be a socket but is a terminal, inspect how the process was launched before troubleshooting a remote peer.

`filan` cannot identify which unrelated process owns a port: use [lsof](lsof.md) or [ss](../iproute/ss.md) for that. Help is built in (`filan -h`); the package also describes its purpose in `man socat`.
