# arptables-translate — convert one ARP rule

`arptables-translate -A INPUT --opcode Request -j ACCEPT` prints a native `arp` family rule. Compare the emitted opcode and hardware/protocol field constraints with the original; implicit ARP header assumptions may appear explicitly in nft output. This is offline translation, not a live ARP query or a policy change.

Check that request and reply policy remains correct **in the surrounding chain**. A translated rule cannot convey the old chain's default policy or its place in the entire path. Preserve an ARP save file for recovery. This package has no `arptables-restore-translate` executable.

Local reference: `man arptables-translate`.
