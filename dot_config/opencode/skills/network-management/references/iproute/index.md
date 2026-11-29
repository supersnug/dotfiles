# Linux links, routes, sockets and queues (iproute2)

Choose the object that can answer the question. A route describes a kernel decision; an ARP entry identifies an on-link next hop; a bridge FDB maps a MAC to a port; a socket belongs to a particular network namespace. These are four different views.

| Question | Local reference |
|---|---|
| Which device, address, policy rule and next hop would an application use? | [ip: links, addresses, routes, neighbors and events](ip.md) |
| Where is the application's network stack? | [ip netns, including unnamed namespaces](netns.md) |
| What is bound, queued or retransmitting? | [ss](ss.md) |
| Which Linux bridge port and VLAN would carry a frame? | [bridge](bridge.md) |
| Where is traffic being queued or dropped? | [tc](tc.md) |
| Need a tabular routing table or an existing event recording? | [routel](routel.md), [rtmon](rtmon.md) |
| Which counters changed? | [ifstat](ifstat.md) (device), [nstat](nstat.md) (protocol), [lnstat](lnstat.md) (kernel tables), [rtacct](rtacct.md) (route realm) |
| Following an older statistics recipe? | [ctstat](ctstat.md) (conntrack), [rtstat](rtstat.md) (IPv4 routing) |
| Is there a separate userspace ARP database? | [arpd](arpd.md) |
| What interfaces does a driver expose? | [genl](genl.md) (netlink families), [devlink](devlink.md) (devices, ports, health), [dpll](dpll.md) (hardware clock) |
| How is a NIC prioritizing traffic? | [dcb](dcb.md) (priority and pause), [netshaper](netshaper.md) (hardware rate limits) |
| Looking for RDMA ports or cluster services? | [rdma](rdma.md), [tipc](tipc.md) |

Start unprivileged. Use the actual interface, namespace, address, table and port from the problem in place of the illustrative identifiers. For local probes and process ownership see [packet and socket diagnostics](../diagnostics/index.md).
