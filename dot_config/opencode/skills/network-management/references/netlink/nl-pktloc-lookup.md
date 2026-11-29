# nl-pktloc-lookup

Decode named packet-header locations from the local `/etc/libnl/pktloc` dictionary. This is an offline lookup:

```sh
nl-pktloc-lookup ip.ttl
```

The packaged `ip.ttl` definition reads one byte (`u8`) at offset 8 from the network-layer header (`net+8`). The result is a field definition, not an observed TTL. Use `--list` to discover available names; check the text file if a local definition differs from a reference. See `man 8 nl-pktloc-lookup`.
