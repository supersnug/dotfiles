# nbdinfo — inspect a block export

`libnbd` provides `nbdinfo`. `nbdinfo --json "$nbd_uri"` reports negotiated export name, size and capabilities. `nbdinfo --is read-only "$nbd_uri"` tests the read-only property by exit status; distinguish a false result from a connection error (see `man nbdinfo`).

For a private local server use `nbd+unix:///?socket=/absolute/path`. A probe opens a client connection and a one-shot server can exit after it disconnects. Plan subsequent readers accordingly.
