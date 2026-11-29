# iwd — identify who manages Wi-Fi

`iwd` is the wireless daemon; `iwctl` is its D-Bus client. An installed package does not tell you whether iwd runs standalone, acts as NetworkManager's Wi-Fi backend, or is idle. Start with checks that do not activate it:

```sh
systemctl is-active NetworkManager.service iwd.service
NetworkManager --print-config | grep -E '^\[|^[[:space:]]*wifi\.backend[[:space:]]*='
```

If NetworkManager is running, use `nmcli device status` to check whether it manages the selected interface. Match any `wifi.backend` setting to the applicable device section; the two services can legitimately run together. On an NM-managed link use [nmcli](nmcli.md) to change the profile or connection, even with the iwd backend. For an existing standalone iwd station use [iwctl](iwctl.md). Do not start iwd or switch backends merely to list networks.

`/etc/iwd/main.conf` normally holds daemon settings; see `man iwd.config`. Under `[General]`, `EnableNetworkConfiguration` controls whether iwd also configures IP (disabled by default). Identify the address and DNS owners before enabling it; two DHCP clients on one link can compete. Network profiles normally live under `/var/lib/iwd` and may contain credentials; use `man iwd.network` for their format without dumping live profiles. Verify association separately from address, route and DNS.
