# Authenticate a local VM operation

Choose the path by **what opens the resource**. Keep the same domain, disk path or daemon URI throughout.

| Resource | Run as | Example |
|---|---|---|
| System guest inventory | `pkexec`, read-only libvirt connection | `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c qemu:///system list --all` |
| Domain management or a query requiring the normal connection | `pkexec`, normal libvirt connection | `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c qemu:///system domcapabilities --virttype kvm --arch x86_64` |
| A modular daemon's admin socket | One privileged command via desktop polkit | `/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-admin -c virtstoraged:///system server-list` |
| A disk path or log file | Current user if readable; otherwise establish **which process** needs access | An error from the QEMU daemon opening a disk is not solved by elevating the `virsh` client. Check the source and its parent directories. |

## Normal libvirt management

1. This user's account lacks direct system libvirt permissions. Start with `pkexec` rather than trying the command unprivileged first. Show the fully resolved executable, URI, target and arguments before each privileged launch. Authenticate in the desktop dialog only.
2. Preserve the tool's connection option: `virsh -c qemu:///system`, `virt-install`/`virt-clone`/`virt-xml --connect qemu:///system`, or a domain-based guest inspector's `-c qemu:///system -d "$vm"`. Include `pkexec` on previews too if they connect. An image-only inspection of a user-readable file (`-a "$image"`) and local `--help` do not require system libvirt access.
3. Keep `virsh -r` on supported inventory queries. It requests a read-only **libvirt connection**, regardless of the client's Unix UID. If **“read only access prevents …”** identifies a query requiring the normal connection, keep `pkexec` and the same URI, and omit `-r`.
4. Check the actual result. For example, after an authorized start request, verify with `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -r -c qemu:///system domstate "$vm" --reason`. Authentication alone does not establish that the VM started.

## Root-only daemon administration

The admin Unix sockets under `/run/libvirt/` are `root:root` mode `0600` here. A normal libvirt management authorization does **not** grant access to them. Select the URI from [virt-admin](references/virt-admin.md); show the **fully resolved command**, including arguments, to the user before executing it. For example, for storage client discovery run:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-admin -c virtstoraged:///system server-list
```

Run the actual command, not a preliminary `pkexec true` or a root shell. Polkit authenticates the launch and `pkexec` returns the tool's output and status to the caller. `--disable-internal-agent` prevents a textual password prompt in the agent shell. Pass the executable by absolute path, arguments separately, and an explicit URI; `pkexec` supplies a minimal environment. A later command may prompt again. For a setter, show the target and proposed value first, then read the same setting back after success.

## If the prompt or command fails

| Outcome | Action |
|---|---|
| User dismissed the desktop dialog (`pkexec` normally exits 126) or policy denied access | Stop. Report that the operation was not authorized. Do not re-prompt or try another elevation method to bypass that decision. |
| No registered agent for the calling session | A background process need not belong to the desktop login. Once the command has returned and the error identifies the missing agent, hand off the same fully resolved `pkexec` command to the user's desktop terminal. If that terminal also lacks a desktop agent, the user can run the same executable, URI and arguments with `sudo --` there. Ask only for the needed non-secret result. |
| `pkexec` returns 127 | Read stderr: this can mean authorization could not be obtained **or** another launch error. A child command can also return its own nonzero status. Distinguish a missing agent from explicit denial or a tool/URI error before offering the terminal fallback. |
| Timeout, disconnected tool, or unsure whether the command ran | Do not launch another copy while the first dialog/command may still be pending. Check completion or inspect the target state first. A terminal handoff is not permission to repeat a mutation. |
| Authentication succeeded but the operation failed | Diagnose the tool's error on the same URI. A missing socket, unsupported operation, image lock or missing disk is not an authentication failure. |

Never request a password, PIN or authentication response in chat, a tool input, an environment variable or a file. The terminal fallback runs the **specific command**, not `sudo -v` for the agent; sudo credentials from another terminal may not apply. No group, sudoers, polkit rule or socket-permission change is part of this flow.

**Check the installed configuration without prompting:** `pkaction --action-id org.libvirt.unix.manage --verbose` shows policy defaults; `/usr/share/polkit-1/rules.d/50-libvirt.rules` adds a group-based rule. Neither establishes the effective authorization of a particular process. `systemctl show virtqemud.socket virtqemud-ro.socket virtqemud-admin.socket -p Id -p Listen -p SocketMode` distinguishes the socket paths. See `man pkexec` for prompt selection and exit codes.
