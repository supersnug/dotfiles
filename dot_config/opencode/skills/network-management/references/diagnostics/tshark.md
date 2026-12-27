# tshark — extract fields from a local echo test

Start the capture with existing capture access, then run `ping -4 -c 1 127.0.0.1` in another terminal:

```sh
tshark -i lo -p -n -f 'icmp and host 127.0.0.1' -s 96 -a duration:10 -c 2 \
  -T fields -e frame.time_relative -e icmp.type -e icmp.seq
```

The columns are seconds since the first frame, ICMP type (`8` request, `0` reply), and sequence number. Match the sequence numbers to pair the observations. The capture stops after ten seconds or two packets, whichever comes first.

`-f` filters **before capture**; `-T fields` limits only the printed columns. For an existing private capture of your own test, filter **after capture** without elevating:

```sh
tshark -n -r "$capture" -Y 'ip.addr == 127.0.0.1 && (icmp.type == 8 || icmp.type == 0)' \
  -T fields -e frame.time_relative -e icmp.type -e icmp.seq
```

A display filter does not redact the original file. Share the selected observations rather than the capture. `man tshark`.
