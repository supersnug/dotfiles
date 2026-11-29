# ssh-sk-helper — FIDO-backed OpenSSH keys

OpenSSH uses `/usr/lib/ssh/ssh-sk-helper` for FIDO authenticator operations. Distinguish `*-sk` keys from ordinary software keys and PKCS#11 smart cards. `ssh-keygen -lf identity_sk.pub` reports the public fingerprint and key type.

If the correct public key was offered but signing fails, confirm the intended authenticator is attached to the client and the owner can satisfy touch or PIN requirements. For an identity in the agent, `ssh-add -T identity_sk.pub` requests a local signing test; it may require user presence. A successful test turns attention to account authorization and key restrictions on the server.

Use normal `ssh`/`ssh-add` entry points; there is no reason to start this helper as a service or collect PINs in logs.

Local reference: `ssh-sk-helper(8)`, `ssh-add(1)`, `ssh-keygen(1)`.
