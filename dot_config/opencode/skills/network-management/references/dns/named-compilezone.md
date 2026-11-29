# named-compilezone — convert zone master-file formats

To review an offline raw zone, emit normalized text to standard output rather than replacing the source:

```sh
named-compilezone -f raw -F text -o - example.test. "$raw_zone"
```

The zone origin still matters for relative names. `-f` selects input format, `-F` output format, `-o` the required destination. Text output expands zone notation; it does not preserve comments and formatting as a source editor would. With a dynamic zone, use a coherent base/journal copy if you require the latest data.

For a staged text-to-raw conversion, run `named-checkzone example.test. "$source"` first, use a new destination with `-f text -F raw`, then verify with `named-checkzone -f raw example.test. "$output"`. Compare serial and important RRsets. The hard-linked check and compile modes have different default check levels; conversion alone is a weaker gate. See `man named-compilezone`.
