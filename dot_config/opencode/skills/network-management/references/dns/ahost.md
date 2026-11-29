# ahost — address lookup through c-ares

```sh
ahost -t a service.example.test.
ahost -t aaaa service.example.test.
ahost -s "$server" -t u service.example.test.
```

`u` requests both families; selecting only one helps interpret partial results. Supplying an address instead of a name requests a reverse lookup. `-D` sets a search domain for this invocation; when checking a suffix problem compare the short name with the absolute name first.

To investigate a library-specific discrepancy, compare with [getent ahosts](getent.md), then use [adig](adig.md) to inspect an explicit RR and its DNS status. A list of addresses proves neither application connectivity nor that libc selected the same source. See `ahost -h`, `man ahost`.
