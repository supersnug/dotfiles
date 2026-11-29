# iw — distinguish radio, association and IP failures

`iw dev` maps wireless PHYs to interface names and types. Select the **managed** interface belonging to the intended adapter; a peer-to-peer or monitor interface on the same PHY is a different object.

```sh
iw dev "$ifname" link
iw dev "$ifname" get power_save
iw reg get
```

`link` shows association, frequency, signal and bitrate or `Not connected`. Association proves neither DHCP nor gateway reachability. If associated, inspect `ip -brief address show dev "$ifname"` and the active profile. If not, check [rfkill](rfkill.md), `nmcli radio wifi`, the NM journal and profile security. `iw phy "$phy" info` reports capabilities and channel restrictions; do not override regulatory settings to force an unavailable channel.

For intermittent problems on the user's own link, compare repeated `iw dev "$ifname" station dump` output (where permitted) for changes in retries, failed frames and signal. A cumulative count alone does not establish current loss. When NetworkManager owns the interface, change the connection using [nmcli](nmcli.md), not a competing low-level association command. Local syntax: `iw help`.
