# unshare — run a check in an isolated network namespace

`unshare` (`util-linux`) creates a **new** namespace for its child program. It cannot inspect a running service's existing network stack; use [lsns](lsns.md) to identify that stack and [nsenter](nsenter.md) to query it. A new network namespace starts with its own interfaces, routing tables and sockets; host uplinks are not inherited.

For a requested local isolation check, first record the host baseline with `/usr/bin/ip -brief link show`. The following is an active, transient namespace creation, not a host inventory command:

```sh
unshare --net -- /usr/bin/ip -brief link show
```

The child should see only its own loopback, initially down. The single display exits; without a persistent handle or remaining references, the namespace is released. Verify the original shell still sees its original interfaces. Repeating `unshare` creates a different instance, so output from separate invocations does not describe one persistent test network.

This example requires permission to create a network namespace; use the skill's desktop authorization only for an approved local diagnostic. No bind mount, device move, host bridge, shell, or outbound connectivity is needed. Only networking is isolated here: the command still uses the caller's filesystem. Sources: `man 1 unshare`, `man 7 network_namespaces`.
