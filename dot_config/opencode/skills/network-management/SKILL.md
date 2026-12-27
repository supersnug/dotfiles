---
name: network-management
description: Manage and troubleshoot CachyOS networking with NetworkManager, iwd, WireGuard, LLDP, routes, DNS/DHCP, DNSSEC, mDNS, firewalls, conntrack, PPP, containers, BPF, SSH, HTTP/TLS and network file services. Diagnose paths, packet captures, throughput and bandwidth use.
---

# Host networking

Use the local shell, packaged utilities and local manuals. No MCP. `$ifname` means the actual interface selected for this task; profile UUIDs, zones, namespaces, peers and addresses must likewise be discovered at execution time. Example destinations are placeholders, not hosts to probe.

**Read tool references on demand.** If you know which tool you need, open its page directly. Otherwise, use the task table and the relevant folder index to select it. For a failure spanning tools, use the [diagnostic workflows](workflows.md) to choose the next check. Read only the pages for tools you will use at that step; do not preload a folder or follow every link in its index.

| Task | Utility references |
|---|---|
| Choose a NetworkManager profile, join Wi-Fi, diagnose carrier or a blocked radio | [NetworkManager and interfaces](references/interfaces/index.md) · [nmcli](references/interfaces/nmcli.md) |
| Identify the Wi-Fi manager or join a network using standalone iwd | [iwd ownership and configuration](references/interfaces/iwd.md) · [iwctl](references/interfaces/iwctl.md) |
| Trace route selection, listeners, bridge membership, queues, NIC/driver state | [iproute2](references/iproute/index.md) · [netlink tools](references/netlink/index.md) · [ethtool](references/interfaces/ethtool.md) |
| Trace a path, interpret a packet capture, test throughput or attribute bandwidth use | [Connectivity diagnostics](references/diagnostics/index.md) |
| Inspect a WireGuard tunnel, identify an LLDP neighbor or calculate an IPv4 subnet | [Interfaces and link tools](references/interfaces/index.md) |
| Resolve a name, inspect split DNS, configure DHCP, validate a BIND zone | [DNS and DHCP](references/dns/index.md) · [DNSSEC](references/dnssec/index.md) · [mDNS and DNS-SD](references/mdns/index.md) |
| Inspect firewall policy or tracked flows, adjust a firewalld zone, check permanent configuration offline | [Firewall and connection tracking](references/firewall/index.md) |
| Attribute local network behavior to an attached BPF program | [BPF diagnostics](references/bpf/index.md) |
| Diagnose a point-to-point link, host namespace or container network | [PPP and PPPoE](references/ppp/index.md) · [Namespaces and containers](references/containers/index.md) · [iproute2](references/iproute/index.md) |
| Diagnose remote login, file transfer, TLS negotiation or an HTTP response | [SSH and SFTP](references/ssh/index.md) · [HTTP and TLS](references/http-tls/index.md) |
| Diagnose a network share, export or RPC service | [SMB and CIFS](references/smb/index.md) · [NFS and RPC](references/nfs/index.md) |

## Start with the requested outcome

- **Look something up.** If the user asks which profile is active, run `nmcli connection show --active`. If they ask for a domain's published mail servers, use `dig "$domain" MX`. Answer the question from that result; an inventory or lookup does not require a fault investigation.
- **Set up or change something.** Identify the specific profile, zone or service that owns the setting and whether the change should survive a restart. For example, to use a new DNS server whenever a particular Wi-Fi network connects, edit that network's saved profile and verify the resolver selected for the link after applying it.
- **Verify or monitor.** Choose the observation that answers the request: compare interface counter samples for traffic over an interval, or compare a zone's runtime and permanent rules to check what will survive a reload.
- **Troubleshoot a reported symptom.** Start with the failing application or connection and use the [diagnostic workflows](workflows.md) to narrow the cause.

## When troubleshooting or applying changes

1. **Determine scope.** Which application, service, interface, address family and network namespace are involved? An SSH login failure after a host key is presented is past routing and TCP. A loopback-only listener will not become reachable by opening a firewall port. A container's `localhost` belongs to that container.
2. **Find the owner.** `nmcli device status`, `ip -brief link`, `ip -brief address` and `ip rule show` describe different layers. For a specific destination, `ip route get "$destination_ip"` asks the kernel which source and path it would choose without transmitting a packet. Consult [host configuration](host.md) before touching a daemon or persistent file.
3. **Ask one discriminating question.** Is the name missing only in this application? Compare `getent ahosts "$name"` with `resolvectl query "$name"` and a query to the intended DNS server. Is a service failing after name resolution? Compare its local listener, selected route and zone, then test the *one intended* service from the relevant side. A single ping timeout does not diagnose a firewall.
4. **Match changes to their lifetime.** `ip` usually changes running kernel state; NetworkManager profiles govern reactivation. `resolvectl` per-link overrides need not survive reconnection. firewalld has separate runtime and permanent configuration. State the owner, intended lifetime and reversal before applying a change. Inspect the corresponding live **and** persistent view afterwards.
5. **Protect the management path.** Before changing a default route, active profile, interface zone or SSH listener, identify whether this session depends on it. Keep a local console, a NetworkManager checkpoint, a timed firewall rule, or another tested recovery path appropriate to the change. Verify a *new* connection before retiring a working one. A lost session is not confirmation of success.

## Authentication

Use ordinary user access for inspection when supported. For NetworkManager, `nmcli general permissions` shows what the **calling session** can do (`yes`, `auth`, `no`). A D-Bus service may request desktop authorization even for some queries. For a command requiring root, show the exact executable, arguments and target, then run it once via `/usr/bin/pkexec --disable-internal-agent /usr/bin/TOOL …`. Do not elevate a shell, store a password, change group membership or install a permissive rule as part of a network operation.

Use desktop authentication for privileges and the application's local secret prompt for Wi-Fi, SSH or share credentials; those are separate challenges. Stop on cancellation or denial. If the calling session demonstrably has no desktop agent and the command has returned, offer the identical command in the user's terminal. If execution was interrupted or completion is unknown, inspect state before retrying. Do not copy private keys, connection secrets, full captures or unredacted leases into a report.
