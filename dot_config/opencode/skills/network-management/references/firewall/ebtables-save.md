# ebtables-save / ebtables-nft-save — export bridge rules

Run `ebtables-save` for a text snapshot of the bridge compatibility rules. Its `ebtables-nft-save` alias reaches the same dispatcher. Look for bridge table names, chain policies and layer-2 match conditions. Keep this snapshot alongside, not in place of, IP-family snapshots when diagnosing a bridged service.

Record stderr and check output before replacing any backup. Neither bridge topology nor the forwarding database is part of this rules file. If the installed service owns persistence, compare with `/etc/ebtables.conf`; use [ebtables-restore](ebtables-restore.md) for an approved rollback.

Local sources: `man ebtables-nft`, `xtables-nft-multi` dispatch list, `/usr/lib/systemd/system/ebtables.service`.
