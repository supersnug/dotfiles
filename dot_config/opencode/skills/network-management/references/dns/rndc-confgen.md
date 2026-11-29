# rndc-confgen — stage a control-channel key

For a newly commissioned instance, in a **new private staging directory**, choose an unused filename:

```sh
(umask 077 && rndc-confgen -a -A hmac-sha256 -c ./staged-rndc.key)
stat -c '%a %n' ./staged-rndc.key
```

`-a` selects automatic key-file format; the explicit `-c` keeps this example away from the default system key. Without `-a`, the tool prints a configuration and server-side example **including the secret**. Don't paste that output into logs. Key generation for a new deployment cannot repair a mismatch on existing peers unless both are intentionally updated.

After approved deployment ensure both intended processes can read their copies without granting general access; verify `rndc status` rather than issuing `reload` as a connectivity test. Keep control-channel keys separate from dynamic-update keys. See `man rndc-confgen`.
