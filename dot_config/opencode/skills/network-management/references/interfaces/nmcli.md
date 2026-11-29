# nmcli — manage NetworkManager profiles and their activation

`networkmanager` supplies `/usr/bin/nmcli`. A **device** is a runtime interface, a **connection profile** is configuration identified by a UUID, and an **active connection** is a particular activation. More than one profile can fit a device. For edits use the chosen UUID, not the first profile or a potentially duplicate name.

```sh
nmcli -f DEVICE,TYPE,STATE,CONNECTION device status
nmcli -f NAME,UUID,TYPE,DEVICE connection show --active
nmcli -f NAME,UUID,TYPE,AUTOCONNECT connection show
nmcli -f GENERAL,IP4,IP6 device show "$ifname"
nmcli -f connection,ipv4,ipv6 connection show uuid "$uuid"
```

The last two commands answer different questions: what was applied, versus what will be requested next time. Check DHCP-derived values and kernel routes as well as manual settings. `unmanaged` means first establish what owns the interface; it is not an instruction to force management. Use `nmcli device monitor "$ifname"` or `journalctl -b -u NetworkManager` for transitions during one activation.

### Wi-Fi

Inspect `nmcli radio wifi`, then `nmcli -f IN-USE,SSID,SIGNAL,SECURITY device wifi list ifname "$ifname" --rescan no`. This uses the cached list. If stale and a scan is wanted, use `nmcli device wifi rescan ifname "$ifname"` and re-list. For a known network use `nmcli connection up uuid "$uuid" ifname "$ifname"`. For a new personal network, have the user enter `nmcli --ask device wifi connect "$ssid" ifname "$ifname"` **in their terminal**, or use a registered desktop secret agent. Do not put the passphrase on the command line or use `--show-secrets`. Enterprise Wi-Fi needs the organization's EAP configuration and certificate validation.

### Change addressing or DNS

Record the old values of the exact properties being changed. For a DNS change set `dns_ip` to the intended resolver and choose whether DHCP-provided DNS should remain. For example, to *replace* IPv4 DNS on a selected profile:

```sh
nmcli connection modify uuid "$uuid" ipv4.dns "$dns_ip" ipv4.ignore-auto-dns yes
nmcli device reapply "$ifname"
```

`connection modify` changes the saved profile; it does not prove the active device changed. Run `reapply` only if that UUID is active there; not all properties can be reapplied. If reactivation is necessary, plan for interruption. Check the profile again, `nmcli -f IP4,IP6 device show "$ifname"` and `resolvectl status "$ifname"`. IPv6 nameservers and other links' routing domains can still govern a query. To reverse, restore **both** saved properties and reapply/reactivate; blank DNS is not necessarily the original value.

For a static IPv4 profile, review `ipv4.method`, `ipv4.addresses` (including prefix), `ipv4.gateway`, `ipv4.routes`, `ipv4.never-default` and `ipv4.route-metric` together. Verify with `ip -4 address show dev "$ifname"` and `ip -4 route get "$dest_ip"`; avoid introducing a second default gateway accidentally. `nmcli device modify` changes the active device without persisting the profile. Do not use it as the only step when the user asked for a durable change.

### Try a new profile without losing the working one

Clone a known profile with `nmcli connection clone uuid "$old_uuid" "$new_name"` using an unused name. Resolve its new UUID, set `connection.autoconnect no` on the candidate, and edit **that** profile. For a connectivity-sensitive activation use an interactive local terminal:

```sh
nmcli device checkpoint --timeout 90 "$ifname" -- \
  nmcli connection up uuid "$new_uuid" ifname "$ifname"
```

While the confirmation is pending, test the management path from a separate session. Confirm only if the right profile, route, DNS and required endpoint all work; otherwise decline or let the timer expire. Checkpoint rollback covers device state, not arbitrary file edits or all saved profiles. Verify the old activation after rollback; review the inactive candidate separately. Do not bring the only management link down just to make `up` work.

`nmcli general permissions` distinguishes `yes`, `auth` and `no`. `nmcli networking connectivity` reads NM's last connectivity classification; adding `check` triggers a new network check. Neither verifies an arbitrary service. Local references: `man nmcli`, `man nmcli-examples`, `man nm-settings-nmcli`.
