# nl-list-sockets

Read the local netlink socket table:

```sh
nl-list-sockets
```

The tool formats `/proc/net/netlink`. `Family` is the Netlink protocol and `Groups` is a multicast membership mask. The column labelled `PID` is the socket's Netlink port ID; do not assume it is always a process ID. Compare buffer memory columns across samples if investigating a slow consumer. For TCP/UDP listeners, use `ss` instead.
