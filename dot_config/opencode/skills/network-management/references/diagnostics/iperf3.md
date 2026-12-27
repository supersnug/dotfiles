# iperf3 — measure a controlled TCP transfer

Start a one-client server on loopback, then run the client in a second terminal on the same host:

```sh
iperf3 -s -B 127.0.0.1 -1 --idle-timeout 30
```

```sh
iperf3 -c 127.0.0.1 -t 5 -b 10M
```

The server listens on TCP port 5201 by default and exits after one test or 30 seconds idle waiting for a client. The client sends for five seconds at a target of 10 Mbit/s. Read the final `receiver` bitrate as delivered throughput; reaching the target shows the path carried the offered load, not its maximum capacity.

Loopback does not exercise a NIC. For a link test, bind the server to its specific LAN address on an owned host and use that same address from the owned client. Agree on the rate and interval first: this test generates real traffic. `man iperf3`.
