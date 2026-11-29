# ddns-confgen — prepare a narrowly scoped dynamic-update policy

When provisioning in a fresh private staging directory:

```sh
(umask 077 && set -C && ddns-confgen -s service.example.test. -k service-updater > update-template.conf)
```

Unlike its `tsig-keygen` hard-link, this invocation pairs a generated secret with instructions and a sample policy. `-s` describes one updated name; `-z` instead generates a zone-oriented example with a wider scope. Inspect the recommended rule locally and restrict record types to those the updater needs. Treat the **whole template** as secret, not just the line labeled `secret`.

The output is a template for different participants, not a ready-made include for every context. Validate the resulting server configuration with [named-checkconf](named-checkconf.md). `update-policy local` can use BIND's own managed session key; don't generate a second key just to diagnose that mode. See `man ddns-confgen`.
