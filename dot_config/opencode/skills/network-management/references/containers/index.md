# Host namespaces and container networking

Start with the process whose connection failed. Use its namespace for route and listener checks. For a Docker-published port, check the selected engine, container binding and host publication separately.

| Question | Utility |
|---|---|
| Is the application using the host's network namespace? | [lsns](lsns.md) |
| What routes or listeners exist in its namespace? | [nsenter](nsenter.md) |
| How does a new, empty namespace differ? | [unshare](unshare.md) |
| What network and published ports are configured for this container? | [docker network ls / list / inspect; docker port / container port](docker.md) |
| Who supplied the engine's bridge settings or port listener? | [dockerd](dockerd.md), [docker-proxy](docker-proxy.md) |

For kernel bridge membership and VLANs, use [bridge](../iproute/bridge.md). A bridge name alone does not identify its owner.
