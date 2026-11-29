# nl-class-add

Adds a traffic-control **class** beneath a classful scheduler. The common options select the device, parent and class ID; the positional kind selects the class-specific parser.

```sh
nl-class-add --help
```

Use `nl-qdisc-list --dev="$dev" --recursive` on the confirmed device to find the owning scheduler and parent. Verify that its kind supports classes and that the proposed ID is free beneath that scheduler. For an approved adjustment of an existing class, distinguish `--update-only` from `--update`, which can create. Check `nl-class-list --dev="$dev" --details` afterward for the ID, parent and actual scheduling parameters.
