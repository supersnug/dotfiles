# tcpdump — did the local echo request and reply appear?

Start this in a terminal with capture access, then run `ping -4 -c 1 127.0.0.1` in another terminal in the same network namespace:

```sh
timeout -s INT 10s tcpdump -i lo -p -n -s 96 -c 2 'icmp and host 127.0.0.1'
```

Look for `echo request` and `echo reply` with the same ID and sequence number. `-c 2` stops after two matching packets; the timeout also stops a quiet capture. If neither appears, check that capture started before the ping and that the interface and address family match.

`-p` avoids requesting promiscuous mode; the filter and `-s 96` limit what is captured. A short snapshot can still include payload. Keep the terminal summary local and share only the outcome; no capture file is needed. `man tcpdump`, `man pcap-filter`.
