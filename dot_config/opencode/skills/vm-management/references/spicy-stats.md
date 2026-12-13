# spicy-stats — observe traffic on a SPICE client connection

Use the guest's [verified display URI](spicy.md) without embedded credentials. Run `spicy-stats --uri="$spice_uri"` as a normal user and stop the measurement after a known interval. This opens its own client connection; coordinate with the console user if the display server allows only one session.

Compare reported bytes read by channel over comparable intervals, such as idle display versus a screen refresh. A cumulative byte count is not a bandwidth rate. These counters describe the SPICE session, not the VM's virtual NIC or all traffic seen by another viewer. If no channels connect, investigate the endpoint and authentication before interpreting a low count. See `spicy-stats --help`.
