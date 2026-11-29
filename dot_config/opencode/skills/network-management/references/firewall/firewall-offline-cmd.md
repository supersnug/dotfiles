# firewall-offline-cmd — prepare permanent configuration offline

Use this only when firewalld is **not running** and no other writer is editing the target. Typical targets are an offline installation or a staged configuration for first boot. On a running host use [firewall-cmd](firewall-cmd.md), including for permanent changes. Do not stop a live firewall merely to use the offline tool. Check service state with `systemctl is-active firewalld.service` rather than contacting its D-Bus client.

`--system-config` selects the local configuration directory (normally `/etc/firewalld`); `--default-config` selects the packaged definitions (normally `/usr/lib/firewalld`). For an image use both from that image so vendor versions match. These options take **firewalld directories**, not the root of the image. Do not invoke the tool without options: the installed client has a legacy configuration migration default.

On a prepared, trusted **offline** copy, first preserve the original local directory including metadata and record whether any overrides are absent. The installed client checks for root even for `--check-config`; use the skill's exact-command privilege procedure for these reads. The following arguments use placeholders for those two directories:

```sh
firewall-offline-cmd --system-config=LOCAL_DIR --default-config=VENDOR_DIR --check-config
firewall-offline-cmd --system-config=LOCAL_DIR --default-config=VENDOR_DIR --get-default-zone
firewall-offline-cmd --system-config=LOCAL_DIR --default-config=VENDOR_DIR --zone=ZONE --list-all
```

For a specifically approved service change, use the same two path options with `--zone=ZONE --add-service=SERVICE`. Query it with `--zone=ZONE --query-service=SERVICE`, repeat `--check-config`, and review exactly which files changed. Where policies are involved, `--info-policy=POLICY` shows the definitions on disk. There is no runtime scope or `--permanent` modifier here: a successful check verifies XML and configuration semantics but does not install rules, verify interface bindings at boot, or test connectivity.

Undo a new allowance offline with `--zone=ZONE --remove-service=SERVICE` and the same directories, or restore the preserved files and remove only overrides created by this change. Recheck before boot. At planned activation verify the effective runtime zone, policy and reachability with the online client. For migration, review warnings and compare the resulting objects individually; legacy module/custom-rule options do not necessarily map to working firewalld rules.

Local references: `firewall-offline-cmd --help`, `man firewall-offline-cmd`, `man firewalld.zone`.
