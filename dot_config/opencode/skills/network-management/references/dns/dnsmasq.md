# dnsmasq — trace a DNS forwarder or DHCP server

**Identify the instance.** dnsmasq can be a standalone service, a child of a network manager, or part of a VM network. Its presence in `pacman` proves none of these is running. Do not start a second server to test an existing one.

```sh
dnsmasq --version
systemctl show dnsmasq.service -p ActiveState -p ExecStart -p ExecStartPre -p DropInPaths
ps -C dnsmasq -o pid,ppid,user,args
ss -lnut 'sport = :53'
```

Inspect startup arguments locally for `--conf-file`, `--conf-dir`, interface/listen address, port, upstreams and lease-file overrides. An inactive unit does not rule out a manager-owned process. `port=0` disables DNS but allows DHCP and other functions. The standalone unit normally syntax-checks `/etc/dnsmasq.conf` before start. Compare with [resolver owner discovery](resolvectl.md): NM using systemd-resolved need not be using dnsmasq for normal host lookups.

**Diagnose DNS.**

1. In the intended instance's trusted configuration, follow `conf-file`/`conf-dir`. List the local sources (`hosts`, additional hosts, DHCP names, `local`, `address`) that might answer without an upstream. `server=/example.test/…` routes that suffix; `local=/example.test/` keeps it local. More specific domains win.
2. Trace the upstream list to its owner. `server=` alone does not stop reading `/etc/resolv.conf`; `no-resolv` does. `resolv-file` can select a different list, and a manager can supply servers via D-Bus. Avoid a loop where dnsmasq forwards to a local stub whose upstream is the same dnsmasq instance.
3. Compare `dig @"$listener" -p "$port" service.example.test. A` with the expected local record or, for a forwarded name, with a query to its **intended** upstream. Check status and answer, then test the original client. A cached positive or negative answer can outlive an upstream change. For validation failures, inspect DNSSEC build support, configured trust anchors, system time, and whether the upstream supplies signed data; a packaged anchor file under `/usr/share/dnsmasq/` does not itself enable validation.

**Diagnose DHCP without soliciting a new lease.** Check which interface/subnet the instance serves, the applicable `dhcp-range`, reservations (`dhcp-host`), tag-dependent options and lease database. Inspect only the affected lease; identifiers can be sensitive. A reservation configures eligibility, not proof of a current lease. `dnsmasq --help dhcp` and `dnsmasq --help dhcp6` list known option names without starting service. For conflicting DNS delivered to a client, compare the DHCP option and active client profile with the actual resolver path before editing the server.

**Check a proposed DHCP range offline.** For example, parse a DHCPv4-only candidate on stdin without loading the system configuration or opening a listener:

```sh
dnsmasq --test --conf-file=- <<'CONF'
port=0
interface=lab0
dhcp-range=192.0.2.50,192.0.2.99,255.255.255.0,4h
dhcp-option=option:router,192.0.2.1
dhcp-option=option:dns-server,192.0.2.53
CONF
```

These example addresses are not a deployment plan. For a real pool confirm subnet and interface ownership, an existing router and resolver accessible to clients, reserved addresses outside the dynamic pool, and the absence of a competing DHCP server on the segment. `port=0` disables the local DNS listener, so the advertised DNS server must exist elsewhere.

**Preflight and verify.** For a trusted, reviewed candidate: `dnsmasq --test --conf-file="$candidate"`. Include paths must make sense in the test environment; configuration can include `conf-script`, which runs code while reading it. A syntax pass does not bind ports, validate pool topology or exercise the lease hook. In `journalctl -b -u dnsmasq -n 50 --no-pager`, distinguish configuration errors (exit 1), network/bind errors (2), and filesystem errors (3). For manager-owned instances consult that owner's logs.

The packaged unit's reload sends SIGHUP: this clears the cache, rereads hosts and specified auxiliary data, and can invoke the lease hook; it **does not reread the main configuration**. Plan an approved restart/reconfiguration through the correct owner for main-file changes. Verify the original listener, one affected query or client lease, and that unrelated interfaces were not enabled as DHCP servers. See `man dnsmasq`.
