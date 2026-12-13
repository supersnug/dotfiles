# nbddump — inspect a bounded range of guest-visible bytes

`nbddump --no-color --offset 0 --length 512 "$nbd_uri"` reads the first sector-sized sample from the chosen export without writing it. For another region, confirm its byte offset and length against the exported size. The offsets refer to the logical disk, not the enclosing qcow2 file.

Use a small sample for a header or signature check, not an unbounded dump of a guest disk. Keep the byte and ASCII columns local when they contain guest data. To inspect files by pathname use the guest filesystem tools instead. `man nbddump`.
