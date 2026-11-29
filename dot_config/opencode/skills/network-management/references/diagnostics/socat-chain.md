# socat-chain.sh — identify the failing stage of an existing chain

`socat-chain.sh -h` displays usage without opening the addresses. This wrapper takes **three address expressions**, building two socat instances with an internal TCP connection. The middle address is restricted to the types the script recognizes; this is not a general arbitrary-length pipeline.

When reading a service's existing diagnostics, distinguish failure to set up its internal connection from failure to open the final endpoint. A listening internal socket by itself does not establish successful end-to-end transfer. Use `ss -ltnp` on the local known port and compare process identities to the service log. The script's `-V` prints commands as they are executed; use `-h` for inspection. Local source: `/usr/bin/socat-chain.sh`.
