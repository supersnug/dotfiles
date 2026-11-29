# virt-cat — read one guest file

`virt-cat --format="$fmt" -a "$image" /etc/os-release` reads the guest path to standard output; no host mountpoint is needed. To select a named domain use `/usr/bin/pkexec --disable-internal-agent /usr/bin/virt-cat -c "$uri" -d "$vm" /etc/fstab`. Read only the requested file; logs and configuration can contain credentials.

The default relies on OS inspection. For install media or a data-only filesystem use `guestfish` with explicit `mount-ro`. For a directory tree use `virt-copy-out`. See `man virt-cat`.
