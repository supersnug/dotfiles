# arptables-restore / arptables-nft-restore — restore ARP policy

This nft-based command consumes ARP save-format data from stdin or a file argument. It replaces prior contents of the respective ARP table. Before an approved restore, inspect the candidate for request and reply paths, check it against [a current ARP snapshot](arptables-save.md), and arrange console recovery. Do not test-apply an empty file or assume IP restore flags are supported here.

`arptables-restore CANDIDATE` applies to runtime. Re-list using `arptables -L -n -v`, verify neighbor resolution on the intended link and recheck a new IPv4 application connection. A cached neighbor can conceal a broken ARP policy for a time. For rollback restore the former ARP snapshot. The packaged service reads `/etc/arptables.conf`; stopping it invokes restore with empty input and is not a status check.

Local references: `man arptables-nft-restore`, `/usr/lib/systemd/system/arptables.service`.
