# nfs-cp — transfer a file using a userspace NFS client

Give `nfs-cp` an explicit source and destination. A remote NFS URL in the **first** position downloads; one in the **second** position writes on the server. Download a published fixture into a new private directory:

```sh
out=$(mktemp -d) && nfs-cp nfs://files.example.org/projects/health.txt "$out/health.txt" &&
    sha256sum "$out/health.txt"
```

Compare the hash with the owner's expected value. After a failed transfer, treat the local destination as partial; use a fresh path for a retry. Remote writes need both export and filesystem permission and may replace existing data. See `nfs-cp(1)`.
