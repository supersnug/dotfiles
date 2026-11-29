# virtsecretd — libvirt storage authentication objects

When a storage backend reports a missing secret reference, `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" secret-list` shows available identifiers and usage, subject to authorization. Compare the referenced UUID or usage name against the pool/domain definition. Check `journalctl -b -u virtsecretd` for access failures.

Diagnosing a reference does not require extracting the secret value. Treat identifiers and usage information as private where appropriate. See `man 8 virtsecretd`.

Use `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c "$uri" secret-dumpxml "$secret_uuid"` to compare the object's usage type, name and persistence with the consumer's XML. A missing object, a mismatched usage and a backend denying validly delivered credentials are separate failures. If even metadata is denied, check the caller's authorization; do not use `secret-get-value` as a connectivity probe. For daemon-side connection issues use [virt-admin](virt-admin.md) on `virtsecretd:///system`.
