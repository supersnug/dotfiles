# routel — lay out a routing table in columns

```sh
routel -4 main
routel -6 local
routel -4 100
```

This packaged Python script calls `ip ... -j route list table ...` and lays out destination, gateway, preferred source, protocol, scope, device and table. Without arguments it requests IPv4 table `0` (all tables). Pass the table explicitly to compare policy domains. A blank gateway is normal for a connected route; a blank column means the corresponding JSON field was absent.

Some attributes, including metrics and detailed multipath data, are not displayed. Use `ip -details route show table 100` for the complete record and [ip route get](ip.md) for an actual selection. See `man routel` and `/usr/bin/routel`.
