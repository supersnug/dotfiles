# virt-admin — manage a local daemon's RPC servers

`virsh` manages domains, networks and pools. `virt-admin` inspects the **servers inside a particular daemon**: their connected clients, worker pools, limits and logging. A guest can be healthy while a storage or network management client is blocked. Choose the daemon that owns the failing operation.

| Operation | System admin URI |
|---|---|
| VM start/stop, domain XML, hotplug | `virtqemud:///system` |
| Virtual networks, bridge creation, managed DHCP | `virtnetworkd:///system` |
| Storage pool discovery, volume operations, refresh | `virtstoraged:///system` |
| Host interface definitions | `virtinterfaced:///system` |
| Guest NIC filter definitions and bindings | `virtnwfilterd:///system` |
| PCI and other host node devices | `virtnodedevd:///system` |
| Storage secret references | `virtsecretd:///system` |
| Managed QEMU log streams | `virtlogd:///system` |
| Libvirt lock-manager clients | `virtlockd:///system` |

## Connect to the right server

For example, if `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c qemu:///system pool-list --all` fails or stalls, examine the storage endpoint:

```sh
d=virtstoraged
admin_uri="$d:///system"
systemctl status "$d-admin.socket" "$d.socket" "$d.service"
stat -c '%A %U:%G %n' "/run/libvirt/$d-admin-sock"
journalctl -b -u "$d.service" --since '10 minutes ago'
```

The configured system admin sockets are root-owned, mode `0600`. Use the [desktop authentication flow](../authentication.md) for each needed admin command. `virt-admin help` needs no privileged connection. A permission error opening `…-admin-sock` is not a full queue; a missing socket calls for inspecting its unit.

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-admin -c "$admin_uri" server-list
```

Set `server` to a **name returned by that invocation**. It is neither a VM name nor necessarily the daemon name. Re-enumerate when switching endpoints. If a helper reports an unsupported operation or a server has no worker pool, use the service journal and the resource-specific diagnostics.

## Distinguish connection limits from slow work

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-admin -c "$admin_uri" server-clients-info "$server"
/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-admin -c "$admin_uri" server-threadpool-info "$server"
/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-admin -c "$admin_uri" client-list "$server"
# Set client_id from this server's client-list.
/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-admin -c "$admin_uri" client-info "$server" "$client_id"
```

- Compare `nclients` with `nclients_max` and `nclients_unauth` with `nclients_unauth_max`. Near the limit, look for repeated connections from one client. `client-info` may identify its Unix PID and UID; match them to the actual process and operation.
- Sample `freeWorkers`, `nWorkers`, `maxWorkers` and `jobQueueDepth` again during the problem. A growing queue, no free workers and workers at their maximum suggest saturation. A single busy sample is inconclusive. For a stuck pool refresh check the underlying mount or I/O before increasing the limit.
- A client ID denotes one connection. Before an approved disconnect, recheck its identity and in-flight work. `client-disconnect "$server" "$client_id"` drops the connection; it does not guarantee that a backend job stops. Inspect jobs and re-list clients afterwards.

## Change and verify one runtime setting

Record the current `*-info` output for this URI and server. For a demonstrated constraint use the matching setter via the same `pkexec` invocation: `server-threadpool-set "$server" --max-workers "$new_max"` or `server-clients-set "$server" --max-clients "$new_limit"`. Keep worker bounds consistent; maximum clients must exceed the unauthenticated maximum. Re-read `*-info`, then check whether the queue or refusal rate changed. Restore the recorded value if it did not help. Runtime tuning does not edit the daemon's persistent configuration.

## Trace one daemon and restore logging

1. Using the same `pkexec` invocation and URI, read `daemon-log-filters` and `daemon-log-outputs`. Record the **values** including an empty filter list. The output destination determines whether to read the journal or a file.
2. Pick a relevant category from `/usr/share/doc/libvirt/html/kbase/debuglogs.html`. For example, on **virtqemud**, `daemon-log-filters '1:qemu'` selects QEMU debug messages if the output threshold admits debug. This replaces the filter list; include any existing filters still needed. To direct a short capture to the journal, use `daemon-log-outputs '1:journald'` after saving the original outputs.
3. Reproduce one operation, inspect the selected destination for its time window, and restore both prior values on the **same URI**. For a previously empty list use `daemon-log-filters --filters ''`; without a value the command only reads. Re-read both settings to verify restoration. Log streams can contain local paths and guest data.

`daemon-timeout` controls idle exit, not request duration. `daemon-shutdown` affects the management daemon and its clients; it is not a guest shutdown command. See `virt-admin help COMMAND`, `man virt-admin` and `/etc/libvirt/libvirt-admin.conf` (client defaults).
