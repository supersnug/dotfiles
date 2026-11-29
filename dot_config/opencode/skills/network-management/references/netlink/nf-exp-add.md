# nf-exp-add

Creates a conntrack **expectation**: the description of a related connection associated with a master connection. For offline syntax discovery:

```sh
nf-exp-add --help
```

The installed help mistakenly labels its usage `nf-exp-list`; the executable named `nf-exp-add` performs a write. For an approved restoration, match the master tuple to [nf-ct-list](nf-ct-list.md), check the expected tuple, mask and lifetime against the saved record, and look for an existing expectation with [nf-exp-list](nf-exp-list.md). Do not expand the mask or replace an existing record to resolve a mismatch. Verify the specific expectation immediately after the restore; it can expire or be consumed.
