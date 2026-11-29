# ssh-pkcs11-helper — identify smart-card provider problems

`ssh`, `ssh-agent` and `ssh-keygen` use `/usr/lib/ssh/ssh-pkcs11-helper` to access keys via a PKCS#11 provider. No separate service or TCP listener is required.

Inspect `ssh -G files.example.net` for `pkcs11provider` and `identityagent`. For an agent-backed identity, compare `ssh-add -l` with the expected public fingerprint. If the token is missing below OpenSSH as well, review configured modules with [p11-kit](../http-tls/p11-kit.md). A visible certificate alone does not establish signing access.

When a legitimate provider is required but rejected, check the agent's provider policy and installed vendor module path. Do not load arbitrary modules or broaden allowlists as a diagnostic shortcut. The parent program passes verbose flags to the helper; invoke the documented parent, not the helper's private protocol.

Local reference: `ssh-pkcs11-helper(8)`, `ssh-agent(1)`.
