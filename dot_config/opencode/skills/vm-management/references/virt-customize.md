# virt-customize — batch changes to an existing guest

On an offline copy, preview an upload with no appliance network:

```sh
virt-customize --dry-run --no-network --format "$fmt" -a "$image" \
  --upload "$hostfile:/etc/motd"
```

After reviewing replacement of `/etc/motd`, repeat without `--dry-run`, then read the file with `virt-cat`. Options execute in order. `--run-command` uses guest userspace at customization time; `--firstboot-command` schedules a command for the next real boot. A dry run cannot prove a scheduled first-boot action succeeded. Do not enable networking merely to upload a local file. See `man virt-customize`.

For configuration owned by a specific guest account, resolve its numeric UID/GID **in the guest** and place `--chown UID:GID:/guest/path` and `--chmod 0640:/guest/path` after the upload. Inspect the resulting owner/mode with `guestfish --ro … -i stat /guest/path`. Uploading a host file and reading its bytes back does not verify permissions or whether the service will accept it.

For a multi-step customization use a private `--commands-from-file "$commands"` so the order is reviewable; do not store passwords in the command list. If a step fails, earlier operations may already have been written. Reopen the copy read-only, identify completed steps, and prefer rerunning from the known-good source on a fresh copy over repeating non-idempotent commands.
