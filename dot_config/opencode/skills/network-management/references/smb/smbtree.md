# smbtree — interpret a legacy browse list

`smbtree` asks the browse infrastructure for a workgroup tree. `--domains` stops at the domain/workgroup level, and `--servers` omits share listings. Because these views depend on browse announcements, they can be empty even for a working modern file service.

```sh
smbtree --help
smbclient //files.example.org/projects --use-kerberos=required -c 'allinfo health.txt'
```

For a report that a known share has vanished from a graphical browser, the second command checks the actual service without browsing the network. If it succeeds, investigate how the site publishes share names or shortcuts; enabling SMB1 merely to populate a browse list is unnecessary. See `smbtree(1)`.
