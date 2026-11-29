# nfsd-iomode-advisor — evaluate export I/O mode

On the server during representative activity, sample a **local exported path** using buffered reads and writes:

```sh
/usr/bin/pkexec --disable-internal-agent /usr/bin/nfsd-iomode-advisor -i 30 -j /srv/projects
```

The JSON report combines export traffic with page-cache, storage and memory-pressure evidence and recommends `read_io`/`write_io` modes. It does not apply those options. An idle interval or non-buffered workload is not a useful baseline; shared storage can include unrelated traffic. If an export policy is changed later, compare the same workload, including client latency, before retaining it. See `nfsd-iomode-advisor(8)`.
