# docker-proxy — attribute a published port

`docker-proxy` is a helper launched by the Engine for some published-port mappings. It is neither a bridge nor a persistent per-container network definition. Docker may publish ports through kernel rules even when there is no proxy process.

From the verified Engine context, `docker --context "$ctx" port "$container"` (alias `docker container port`) shows the container port, transport, host binding address and port. On that same host, compare `ps -C docker-proxy -o pid,ppid,user,comm` and `ss -lntu` with the expected binding. A loopback-only mapping differs from a wildcard binding. Lack of a visible listener is not conclusive for a kernel-forwarded mapping; a visible listener does not prove the application is listening inside the container.

Resolve intent at the container or Compose `ports:` definition and at the Engine's `userland-proxy` setting. Do not start/kill a proxy or copy all container inspection data to diagnose a port. Local sources: `pacman -Qo /usr/bin/docker-proxy`, `man docker-port`.
