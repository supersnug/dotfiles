# hostnamectl — distinguish static, transient and display names

```sh
hostnamectl --static hostname
hostnamectl --transient hostname
hostnamectl --pretty hostname
```

These single-value reads avoid the unrelated machine identifiers in the full `status` report. A configured static name generally takes precedence; a transient value can come from DHCP or another network manager. A pretty name is for display and need not be a valid DNS label. Service/bus errors mean hostnamed could not be contacted; compare `hostname` in the current namespace.

With a name argument, the `hostname` verb is a setter. Before an approved rename find who supplies the current value; check each name again afterwards, including after reactivation of the network profile. Check authoritative DNS or Avahi separately when clients need a discoverable name. See `man hostnamectl`, `man hostname`.
