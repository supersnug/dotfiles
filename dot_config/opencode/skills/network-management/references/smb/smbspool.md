# smbspool — deliver a CUPS job to an SMB printer

CUPS invokes this backend with job ID, user, title, copies, options and optionally a filename. The queue's device URI identifies a print share (`smb://server/printer`); keep passwords out of it. Test backend installation and, on a CUPS client, the existing queue without submitting or duplicating a job:

```sh
readlink -f /usr/lib/cups/backend/smb
lpstat -p office
```

Substitute the configured queue name. If it is stopped, inspect the scheduler's reported reason and verify the print share and its authentication method with the print administrator. A successful file-share login does not establish printer access. Let the scheduler supply the backend job arguments and the site's credential mechanism. See `smbspool(8)`.
