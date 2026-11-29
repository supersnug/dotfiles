# nl-monitor

Watch route-netlink updates in the current namespace. Choose a group explicitly to limit output:

```sh
nl-monitor --help
timeout 5s nl-monitor --format=details link
```

`link` covers interface lifecycle and attribute changes; `ipv4-ifaddr` covers IPv4 address notifications. Unlike `nl-link-list`, a monitor does not begin with a snapshot of everything already configured. Pair a short watch with before/after dumps. Timeout status 124 ends an observation window; an unknown group or failed subscription makes the window unusable.
