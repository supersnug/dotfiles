# spicy — open the guest's SPICE display

For a running system guest, discover its display endpoint using the [system libvirt authentication flow](../authentication.md):

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c qemu:///system domdisplay "$vm" --type spice
```

Use the selected guest name or UUID. Omit `--include-password`. If there is no SPICE endpoint, inspect the running domain's graphics type before trying a viewer. A local Unix socket or loopback listener is local to the hypervisor; a wildcard bind address is not a remote destination.

Run `spicy --uri="$spice_uri"` as the desktop user with the verified, credential-free endpoint. For a remote TLS display use the configured TLS endpoint and CA (e.g. `spice+tls://` and `--spice-ca-file="$ca"`); keep any password in the viewer's prompt. Seeing the intended console confirms the display path, not guest IP connectivity. Closing the viewer leaves the VM running. See `spicy --help-spice`, `man spice-client`.
