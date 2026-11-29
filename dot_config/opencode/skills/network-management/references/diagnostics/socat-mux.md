# socat-mux.sh — distinguish one shared target from separate sessions

`socat-mux.sh -h` describes the **listener** and **target** parameters, then exits. This helper keeps one target connection for multiple clients. Data from any client goes to that target; data from the target goes to all clients. Unlike the [broker](socat-broker.md), the target is a distinct endpoint.

The packaged script joins its two socat instances over loopback UDP broadcast and looks for free internal ports. When an existing mux reports an address-in-use error, identify whether the conflicting port is the configured listener or one of those internal sockets using `ss -lnt` and `ss -aun`. Interleaved responses can follow directly from sharing the target byte stream. `-V` runs verbosely rather than validating configuration offline. Source: `/usr/bin/socat-mux.sh`.
