# ssh-keyscan — observe a server's candidate public host key

To inspect one administered endpoint before login:

```sh
ssh-keyscan -T 5 -p 2222 -t ed25519 files.example.net | ssh-keygen -lf -
```

`-T` bounds inactivity; `-t` requests a specific key type. The scanner writes known-hosts records to stdout and diagnostics/banners to stderr. The second command reports the candidate fingerprint without writing a known-hosts entry. No result may mean a timeout, wrong port or a server without that key type.

Compare the fingerprint against a separately authenticated source, e.g. `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` on the server console. Even two matching scans via the same network do not authenticate the host. If the trusted value differs, leave the current trust records intact and check destination, rotation and load-balancer membership. See [ssh-keygen](ssh-keygen.md) for targeted lookup.

Local reference: `ssh-keyscan(1)`, `ssh-keygen(1)`.
