# sftp-server — diagnose the SSH file-transfer subsystem

`sshd` invokes `/usr/lib/ssh/sftp-server` over an authenticated channel. `internal-sftp` is an alternative built into the daemon, useful in chroots. Neither requires a second network port.

1. Run `/usr/lib/ssh/sftp-server -Q requests` locally to list request names this external binary understands. This does not start a listener or report the live policy.
2. Read the effective [sshd configuration](sshd.md) for the affected account. Inspect `Subsystem sftp`, `ForceCommand`, and `ChrootDirectory`. Confirm the configured external binary is available where it will execute; `internal-sftp` does not require the external binary or its runtime in the jail.
3. A failed subsystem request points to the mapping or startup; successful listings but failed writes suggest filesystem permissions, read-only mounts, `-R` (read-only) or request allow/deny lists. A chroot requires root-owned path components that are not writable by group or others; use a separate user-writable child for uploads rather than weakening the chroot root.

Verify with a fresh [SFTP listing](sftp.md) after an authorized repair. A successful ordinary SSH shell alone does not exercise the subsystem.

Local reference: `sftp-server(8)`, `sshd_config(5)`.
