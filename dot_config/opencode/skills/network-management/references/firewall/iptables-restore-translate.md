# iptables-restore-translate — convert an IPv4 save file

`iptables-restore-translate -f IPV4_SAVEFILE` reads a text file produced by an IPv4 save frontend and writes native nft commands to stdout. Despite “restore” in the name it is a converter, not a loader. A trusted readable file suffices; no root or live ruleset is needed.

For migration review, compare table blocks, base chains and policies, hook priorities, jumps, extension matches and rule order with the original. Inspect stderr and comments for untranslatable lines. Generated `add` commands do not define a safe replacement strategy for an already populated table. Keep the original backend snapshot; stage a reviewed native file and validate it using [nft](nft.md) before planning the handover of ownership.

Local references: `iptables-restore-translate --help`, `man iptables-restore-translate`.
