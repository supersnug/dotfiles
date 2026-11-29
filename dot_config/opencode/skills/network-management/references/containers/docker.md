# docker — inspect container networks and port publication

**Choose the Engine first.** `docker context show` and `docker context ls` are client-side checks. Account for `DOCKER_CONTEXT`, `DOCKER_HOST`, `--context` and `--host`: the same network name can refer to different Engines. For the intended named context, `docker context inspect "$ctx" --format '{{.Endpoints.docker.Host}}'` shows the endpoint without dumping TLS material. Only compare to the local kernel if that endpoint actually serves this host; rootless networking can also live in a different namespace.

For a local system Engine, check `systemctl is-active docker.service` before connecting; a listening `docker.socket` can activate an idle service. When the intended Engine is running and access is already authorized, these requests inspect existing objects:

```sh
docker --context "$ctx" network ls --format 'table {{.ID}}\t{{.Name}}\t{{.Driver}}\t{{.Scope}}'
docker --context "$ctx" network inspect "$net" --format '{{.Name}} {{.Id}} {{.Driver}} {{json .IPAM.Config}}'
docker --context "$ctx" network inspect "$net" --format '{{range .Containers}}{{println .Name .IPv4Address .IPv6Address}}{{end}}'
docker --context "$ctx" network inspect "$net" --format '{{index .Options "com.docker.network.bridge.name"}}'
```

- **Bridge:** compare the reported bridge name, or the candidate `br-` plus the first 12 network-ID characters for a user-defined bridge, with `ip -d link show type bridge`. Confirm the subnet/gateway with `ip -br addr show dev "$br"` and membership with `bridge link show master "$br"`. A missing option does not mean no bridge; `docker0` is only the usual default bridge name.
- **Other drivers:** `host` shares the Engine host's network namespace; `none` does not provide an external path. Overlay, macvlan, and ipvlan networks should not be identified by looking for a `br-` interface. A network inspection on one Engine is not a census of endpoints on all swarm nodes.
- **Ownership and intent:** an endpoint IP in the expected subnet establishes attachment, not service availability. Use `docker --context "$ctx" port "$container"` for published ports; compare with [docker-proxy](docker-proxy.md). For a Compose network, compare project/network labels (selectively inspect `com.docker.compose.project` and `com.docker.compose.network`) to the project's `networks:` declaration and check whether it refers to an external network. Engine defaults belong to [dockerd](dockerd.md).

If access is denied, report the selected socket/context and failure rather than switching to an unrelated root context, changing socket permissions, or joining the Docker group. Use `man docker-network-ls`, `man docker-network-inspect`, `docker network ls --help` (`docker network list` is an alias) and `man docker-port`.
