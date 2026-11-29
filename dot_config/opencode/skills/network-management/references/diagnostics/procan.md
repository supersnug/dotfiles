# procan — compare a relay's launch environment

```sh
procan
procan -c
```

The default report describes **procan's own** process: identities, terminal, umask and resource limits. Run it in the same launch context as the failing user command. A low open-file soft limit can explain a relay failing to create additional sockets, while an unexpected umask can explain permissions on a newly created Unix socket. A shell-launched report is not a measurement of an already running service; for that process use its known `/proc/PID/limits`.

`-c` prints compile-time C definitions instead of the process report. `procan -h` is the local option reference; see also `man socat`.
