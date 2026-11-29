# ebtables-translate — convert one Ethernet bridge rule

`ebtables-translate -A FORWARD -p IPv6 -j ACCEPT` prints nft text for the `bridge` family, with an Ethernet type match. A bridge rule matching the IPv6 EtherType is not equivalent to an IP-layer input rule. Use this command without privileges to inspect a reviewed bridge rule during migration.

Compare the bridge hook and source chain, direction, link-layer matches and target semantics. Reconstruct surrounding tables/chains deliberately; do not pipe the output into a live firewall. For a bridge save file, review statements individually: the package supplies no whole-file bridge restore translator.

Local references: `man ebtables-translate`, `man ebtables-nft`.
