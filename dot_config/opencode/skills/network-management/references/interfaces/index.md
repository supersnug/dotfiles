# Connections, interfaces and radios

| Utility | Choose it for |
|---|---|
| [NetworkManager](NetworkManager.md) | Effective daemon configuration, service ownership and logging |
| [nmcli](nmcli.md) | Active/saved profiles, address and DNS configuration, Wi-Fi, safe activation |
| [nmtui](nmtui.md) | Interactive NetworkManager menu for a local terminal |
| [nmtui-edit](nmtui-edit.md) · [nmtui-connect](nmtui-connect.md) · [nmtui-hostname](nmtui-hostname.md) | Direct entry points to the profile editor, activation and host identity screens of nmtui |
| [nm-online](nm-online.md) | Distinguish a boot wait from actual endpoint availability |
| [nm-dispatcher](nm-dispatcher.md) | Event hooks, hook order and activation stalls |
| [nm-initrd-generator](nm-initrd-generator.md) | Interpret a requested early-boot network profile offline |
| [wg](wg.md) · [wg-quick](wg-quick.md) | Check a WireGuard peer's handshake and traffic; identify who set up the tunnel and routes |
| [ipcalc](ipcalc.md) | Calculate IPv4 network boundaries and compare candidate subnets offline |
| [iw](iw.md) | Wireless PHY capabilities, association, signal and regulatory restrictions |
| [iwd](iwd.md), [iwctl](iwctl.md) | Identify the wireless daemon and its owner; inspect or connect a standalone station |
| [iwmon](iwmon.md), [hwsim](hwsim.md) | Read a wireless control trace or list simulated radios |
| [ead](ead.md) | Identify the iwd package's separate wired authentication daemon |
| [rfkill](rfkill.md) | Kernel hardware and software radio blocks |
| [ethtool](ethtool.md) | Ethernet link negotiation, driver settings and error counters |
| [lldpcli](lldpcli.md) · [lldpd](lldpd.md) | Identify the advertised switch port, watch neighbor changes and determine which LLDP listener has the data |
| [ndptool](ndptool.md) | IPv6 neighbor discovery and router advertisements on a local link |
| [teamd](teamd.md), [teamdctl](teamdctl.md), [teamnl](teamnl.md) | Configured team devices: daemon, runner state and kernel options |
| [bond2team](bond2team.md) | Interpret legacy bond options as team configuration, without applying it |

For routes, sockets, virtual Ethernet and Linux bridges use the [iproute2 index](../iproute/index.md).
