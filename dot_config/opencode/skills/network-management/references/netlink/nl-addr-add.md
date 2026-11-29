# nl-addr-add

Assigns a local IP address and prefix to a link in the current namespace. Read the syntax before preparing a change:

```sh
nl-addr-add --help
```

Identify the device with `nl-link-list --details` and inspect its addresses with `nl-addr-list --dev="$dev" --details`, using the confirmed interface name for `dev`. Match the proposed local prefix, address family and any peer or lifetime fields to the approved configuration. Do not use `--replace` to work around an unexpected existing address. After the authorized addition, repeat the address listing; for IPv6 check whether duplicate-address detection has completed.
