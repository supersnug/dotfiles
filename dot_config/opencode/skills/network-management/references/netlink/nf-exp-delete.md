# nf-exp-delete

Removes a conntrack expectation. Deleting a pending expectation does not close the master connection or remove a related connection that has already formed.

```sh
nf-exp-delete --help
```

Although its help says `nf-exp-list`, this binary sends a deletion request. First read [nf-exp-list](nf-exp-list.md) and identify the exact family, master and expected tuple. Stop if that record has already expired or no longer matches the approved removal. Afterward re-read expectations to confirm the named record is absent and other expectations for the same master remain.
