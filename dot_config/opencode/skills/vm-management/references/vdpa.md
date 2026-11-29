# vdpa — inspect the provider behind a guest's accelerated virtio device

```sh
vdpa mgmtdev show
vdpa dev show
vdpa dev config show
```

A management device is a **provider** capable of creating vDPA devices. `dev show` describes provisioned instances; it is normal for the provider list to be nonempty while the instance list is empty. Match an instance to its management device, then inspect its network configuration (e.g. MAC, MTU, queue pairs when available).

For an existing device and queue, `vdpa dev vstats show vdpasim0 qidx 0` requests vendor-specific statistics; substitute the observed device name and valid queue index. A driver may not export them. Inspecting the instance does not attach it to a guest or prove guest traffic is flowing. See `man vdpa-mgmtdev`, `man vdpa-dev`.
