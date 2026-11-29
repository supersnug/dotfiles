# avahi-publish — temporary DNS-SD or address registration

First confirm the real listener, correct port and intended LAN audience. For an explicitly requested temporary advertisement of your service listening on TCP 8080:

```sh
avahi-publish -s 'Example status' _http._tcp 8080 'path=/status'
```

The foreground publisher registers with the running daemon; leave it running while another client on the same link uses `avahi-browse -rt _http._tcp`. Check the resolved target, port and TXT fields, then verify the actual application. This command does not start a web server, create a firewall allowance or supply authentication. Never put credentials in TXT.

`avahi-publish-service` selects `-s`; `avahi-publish-address` selects `-a HOSTNAME ADDRESS` for a mapping you control. Address mode can also publish a reverse entry (`-R` disables that). Registering a name doesn't assign the address to an interface. Stop the temporary publisher with Ctrl-C and verify withdrawal, allowing for cache timing. For persistent advertisements inspect the service definitions owned by [avahi-daemon](avahi-daemon.md). See `man avahi-publish`.
