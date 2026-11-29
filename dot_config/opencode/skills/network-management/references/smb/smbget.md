# smbget — retrieve one published SMB file

Unlike `smbclient`'s UNC and in-session path, `smbget` takes a full `smb://` URL. Fetch a known fixture to a fresh private local directory:

```sh
out=$(mktemp -d) && smbget --use-kerberos=required --encrypt -o "$out/health.txt" smb://files.example.org/projects/health.txt &&
    sha256sum "$out/health.txt"
```

Verify the digest against the publisher's expected value. `--resume` is appropriate only when the partial file is confirmed to be the same remote object; a fresh destination avoids mixing versions. Keep credentials out of the URL. For a metadata-only test use [smbclient](smbclient.md). See `smbget(1)`.
