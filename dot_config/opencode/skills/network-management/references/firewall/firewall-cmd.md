# firewall-cmd — query or change a running firewalld

## Identify exactly what governs the traffic

```sh
firewall-cmd --state
firewall-cmd --get-default-zone
firewall-cmd --get-active-zones
firewall-cmd --zone=ZONE --list-all
firewall-cmd --permanent --zone=ZONE --list-all
firewall-cmd --get-active-policies
firewall-cmd --info-policy=POLICY
firewall-cmd --info-service=SERVICE
```

`--state` distinguishes a running daemon from one that failed at startup or is not running. For a stopped daemon use the unit status and journal; don't start it just to inspect files. Active zones list interface and source bindings. The default zone also handles otherwise unbound traffic; it need not appear as an explicit binding. For a known interface, `--get-zone-of-interface=INTERFACE` checks its assignment. Select the zone explicitly on each change. In `--list-all`, compare services, explicit ports, rich rules, target and bindings. A service may include several ports or other services: inspect the definition before enabling it. Inspect ingress and egress zones and target/priority for policy-controlled forwarding.

## Runtime trial, validation and persistence

Zone membership queries such as `--zone=ZONE --query-service=SERVICE` report `yes`/0 or `no`/1; an authorization or daemon error is a different finding. Query both runtime and `--permanent` first. Record pre-existing values, confirm the change owner and retain a separate recovery console when changing access. If an intended service is absent from **both** scopes, a bounded trial is:

```sh
firewall-cmd --zone=ZONE --add-service=SERVICE --timeout=5m
firewall-cmd --zone=ZONE --query-service=SERVICE
```

Test the intended application with a fresh connection during the window. `yes` reports rule membership, not that a process is listening or that an upstream firewall permits the connection. A timeout is runtime only and cannot be combined with `--permanent`. If the trial fails, remove the addition with `--zone=ZONE --remove-service=SERVICE` or let it expire. Do not remove an item that was already allowed before the trial.

To keep the validated allowance, use `--permanent --zone=ZONE --add-service=SERVICE` and `--check-config`. The permanent addition does not cancel the runtime timer. Either coordinate a standard `--reload` after reviewing **all** runtime-only differences, or let the trial expire and explicitly add the ordinary, untimed runtime allowance (plan for that gap). Query both scopes again. When no temporary trial is involved, a scoped addition or removal in each scope avoids a global reload. Take care with exceptions: for example `--set-default-zone` changes both scopes.

## Recovery and diagnosis

- `--reload` generally replaces runtime from permanent while retaining connection state. Existing sessions can conceal a broken rule for **new** connections. The deprecated direct interface has a documented exception when `FlushAllOnReload=no`. A complete reload is disruptive and is not the ordinary apply step.
- `--runtime-to-permanent` overwrites permanent configuration with the active runtime configuration. Use only when the **entire** reviewed runtime configuration is intended, including unrelated changes by other clients. It is not a save button for the last rule.
- Undo a mistaken addition by removing **only that addition** in each affected scope. For a mistaken removal restore the exact prior object and bindings. Validate the permanent config; query runtime and test new traffic again. A reload is appropriate for rollback only when the permanent configuration is known good and all discarded runtime changes are accounted for.
- Use one item per command for critical changes. The client can report overall success for sequence options when only some items succeeded; inspect warnings and query each result.

Local references: `man firewall-cmd`, `man firewalld.service` (section 5, service definition), `man firewalld.zone`, `man firewalld.policy`, `man firewalld.richlanguage`.
