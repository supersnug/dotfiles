# arptables-save / arptables-nft-save — export ARP rules

Both names emit the ARP compatibility table to stdout. `arptables-save -c` includes packet and byte counters; without `-c` the result is easier to diff. Check the chain policies and ordered request/reply rules, and confirm that the output was complete before using it as a backup.

Compare the saved rules with the expected `/etc/arptables.conf` if the packaged unit owns them. Differences may be runtime-only or come from a different owner: do not overwrite the boot file solely because the two differ. This is firewall state, not the neighbor cache. To restore use [arptables-restore](arptables-restore.md).

Local references: `man arptables-nft-save`, `/usr/lib/systemd/system/arptables.service`.
