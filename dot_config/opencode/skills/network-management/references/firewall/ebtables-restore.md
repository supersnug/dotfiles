# ebtables-restore / ebtables-nft-restore — restore bridge policy

The bridge frontend accepts `ebtables-save` syntax. Compare the candidate with a fresh bridge snapshot, including filter policies and jumps. A rule intended for bridge FORWARD can affect guests without affecting the host's own connection. Ensure access to the bridge host independently of the bridge being changed.

For an approved runtime restore, `ebtables-restore < CANDIDATE` supplies the file on stdin. The shell doing the redirection must be allowed to read it. Treat restore as replacing the affected rules; `--noflush` changes that behavior and does not make repeated appends safe. Check `ebtables -t filter -L --Lc` and verify a fresh connection through the bridge. If it fails, restore the pre-change **bridge** file, not an IP dump. `/etc/ebtables.conf` is read by the packaged service; stopping the unit feeds empty input to restore.

Local sources: `ebtables-nft-restore` usage, `man ebtables-nft`, `/usr/lib/systemd/system/ebtables.service`.
