# pon

The `pon` shell wrapper starts `pppd`. `pon -h` displays the installed wrapper's usage without starting a link. With a named peer it checks `/etc/ppp/peers/PEER` then calls `pppd call PEER`. Additional arguments become daemon options. With **no arguments**, it can execute `/etc/ppp/ppp_on_boot` or use the `provider` peer; it is not a status command.

Use `stat -- "/etc/ppp/peers/$peer"` for an already identified peer and check existing [pppd ownership](pppd.md). `pon "$peer"` is for an authorized standalone start; an existing `ppp@` instance or NetworkManager profile should be operated by its owner. Verify the matching daemon, interface address and route after startup. A wrapper returning success does not prove that authentication and address negotiation completed. Local source: `/usr/bin/pon` and `man 1 pon`.
