# firewalld — the policy owner

The daemon compiles zones, services, policies and their bindings into kernel rules. Zones describe trust for traffic classified by interface or source; a service describes traffic such as ports/protocols; a policy can govern traffic between ingress and egress zones, including the symbolic `HOST` endpoint. Knowing a port appears in a service definition does not tell you whether it is allowed for a particular source.

Start with `systemctl is-active firewalld.service` and `systemctl cat firewalld.service`. To diagnose a failed start, read `journalctl -b -u firewalld.service --no-pager`; look for the first configuration or backend error. Do not start another instance to get a status report. The installed unit has the D-Bus service alias `dbus-org.fedoraproject.FirewallD1.service` and conflicts with several iptables-family restore services. Absence of a `Conflicts=` line for another manager does not establish that it is safe to start both.

Packaged defaults are in `/usr/lib/firewalld`; permanent local definitions and `firewalld.conf` belong in `/etc/firewalld`. A local definition with the same name overrides the vendor object. Read the effective `FirewallBackend`, `FlushAllOnReload` and related settings with their documented defaults in `man firewalld.conf`. Use [firewall-cmd](firewall-cmd.md) for a running daemon; use [firewall-offline-cmd](firewall-offline-cmd.md) only offline. In particular, don't repair a generated chain by editing it with `nft`: the next reload can discard the edit, or ownership protection can reject it.

An interface can receive its zone from a NetworkManager connection profile. If the assignment reverts at reconnect, check the profile's `connection.zone` as well as the active zone. For a persistence issue compare the permanent object with runtime before considering a reload.

Local references: `man firewalld`, `man firewalld.zones`, `man firewalld.policies`, `man firewalld.conf`, `/usr/lib/systemd/system/firewalld.service`.
