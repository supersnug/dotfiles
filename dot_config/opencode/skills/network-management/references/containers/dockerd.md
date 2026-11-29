# dockerd — locate the engine's bridge configuration

The Docker Engine owns its network definitions and, depending on driver and mode, bridges, veth links, NAT and published-port rules. The CLI and daemon need not be on the same machine. `dockerd` itself is not the diagnostic client: starting it manually may create interfaces and alter packet handling.

Use `systemctl show docker.service -p MainPID -p ActiveState -p FragmentPath -p DropInPaths`, `systemctl is-active docker.socket` and `ps -C dockerd -o pid,ppid,user,comm` to locate an existing system daemon. For a rootless context, check that user's `systemctl --user` units instead. A socket alone is not a running daemon.

For the system daemon, `/etc/docker/daemon.json` is the normal config file; for rootless mode it normally resides under `${XDG_CONFIG_HOME:-$HOME/.config}/docker/daemon.json`. The actual unit/drop-ins may set `--config-file` or flags. Inspect only settings relevant to the question, such as `bridge`, `bip`, `default-address-pools` or `userland-proxy`. The existing network object's inspected IPAM values are stronger evidence of its current subnet than a default for future networks. Verify via the [selected Engine](docker.md) and kernel bridge membership, without restarting the daemon. Local sources: `dockerd --help`, `pacman -Ql docker`.
