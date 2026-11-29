# nl-qdisc-delete

Removal of a qdisc can remove attached classes and filters. To look up this tool's selectors and confirmation behaviour offline:

```sh
man 8 nl-qdisc-delete
```

First run `nl-qdisc-list --dev="$dev" --recursive`. Select the exact parent, handle and kind on that device, and record the subtree for recovery. On an approved removal use `--interactive` with those selectors, leaving the default answer at no. Read the tree again: the kernel may install a default discipline after a root qdisc is removed, so verify the old handle/kind and its children rather than expecting a blank listing.
