# ssh-keygen — fingerprints, host records and user key pairs

For a host identity warning:

1. Read the filename and line number in the warning. Use [ssh](ssh.md) to confirm the hostname, `HostKeyAlias`, port and known-hosts files. Look up the effective lookup name; `-F` also finds hashed entries:

   ```sh
   ssh-keygen -F files.example.net -l -f ~/.ssh/known_hosts
   ssh-keygen -F '[files.example.net]:2222' -l -f ~/.ssh/known_hosts
   ```

2. Obtain a fingerprint independently from the owner, authenticated inventory, or server console. On the server, `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` prints the **public host** fingerprint. Compare the same algorithm and full SHA256 value with the candidate; a [keyscan](ssh-keyscan.md) alone is not verification.
3. If rotation has been confirmed, preserve the known-hosts file and review the affected records. `ssh-keygen -R '[files.example.net]:2222' -f ~/.ssh/known_hosts` edits that file and removes **all key types** for that lookup name. For port 22 use the bare lookup name. Install the independently authenticated replacement(s) using the site's trust process and retest with `StrictHostKeyChecking=yes`. For a shared CA record (`@cert-authority`) or centrally managed file, resolve it with the policy owner rather than deleting the record.

For a **new user identity**, choose a previously unused path: `ssh-keygen -t ed25519 -f ~/.ssh/files_admin`. Set its passphrase at the local prompt. Send only the `.pub` file; `ssh-keygen -lf ~/.ssh/files_admin.pub` identifies it. For an OpenSSH user or host **certificate**, `ssh-keygen -L -f identity-cert.pub` shows principals, validity and signing CA; it does not establish that the other side trusts that CA.

Local reference: `ssh-keygen(1)`, `sshd(8)` (known-hosts format).
