# setcifsacl — edit an ACE through a mounted path

Use the identity authorized to change the **server** object's permissions. First read its named and raw descriptors with [getcifsacl](getcifsacl.md). On a dedicated test file, if the approved read grant is absent, substitute the intended existing group:

```sh
setcifsacl -A 'ACL:EXAMPLE\ProjectReaders:ALLOWED/0x0/READ' /mnt/projects/acl-test.txt
getcifsacl /mnt/projects/acl-test.txt
```

`-A` adds the entry while preserving the preferred ACE ordering; do not keep adding it on retries. Verify access in a separate member login. To withdraw that one added ACE, use `-D` with the exact matching entry and verify again. `-S` replaces the entire ACL, which would also remove unrelated entries. See `setcifsacl(1)`.
