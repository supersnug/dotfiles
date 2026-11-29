# socat-broker.sh — recognize group fan-out

`socat-broker.sh -h` prints the packaged wrapper's argument syntax and exits before creating any sockets. A normal invocation takes **one listener address**. It arranges a forked socat instance for each client and uses a loopback IPv4 broadcast socket to relay each client's data to the others.

When diagnosing an existing broker, distinguish its external listening port from its internal UDP port in `ss -lnt` and `ss -aun`. Multiple child processes and fan-out are expected. A wildcard listener is not made loopback-only just because the internal broadcast is on loopback. `-V` displays commands **during execution**; it is not a dry run. Local source/help: `/usr/bin/socat-broker.sh`.
