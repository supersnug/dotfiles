# virt-tail — follow named guest log files

`virt-tail --format="$fmt" -a "$image" /var/log/messages` follows a full guest path; first check that the guest actually writes that file. A journal-only installation may have no `/var/log/messages`; use `virt-log` instead.

The reader continues until interrupted, the files disappear or an error occurs. A static offline copy cannot produce new log entries, and reading concurrently changing disk state is not a consistent live monitoring strategy. For a running guest prefer its own logging interface. See `man virt-tail`.
