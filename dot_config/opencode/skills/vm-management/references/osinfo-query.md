# osinfo-query — find the guest OS profile

Use `osinfo-query os` to find a short ID for the intended guest, then `osinfo-query os "short-id=$os_id"` to inspect the matching record. The command is from `libosinfo`; records are installed separately by `osinfo-db`.

Use a matching profile for `virt-install --osinfo`. This selects guest defaults and does not inspect an ISO or the installed OS. See `man osinfo-query`.
