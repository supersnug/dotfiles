# spice-webdavd — trace a SPICE shared folder into the guest

The `phodav` package supplies a **guest-side** service that carries WebDAV through the SPICE channel. First confirm the viewer has the intended directory selected for sharing and the guest definition contains the channel. Inside the guest, check the channel, service and local listener separately:

```sh
ls -l /dev/virtio-ports/org.spice-space.webdav.0
systemctl cat spice-webdavd.service
journalctl -b -u spice-webdavd.service
ss -ltn
```

In the CachyOS package, the udev rule requests the service when that channel appears, and the packaged unit passes `-p 9843`. Verify the guest's actual unit and overrides. A missing channel points back to the VM/viewer; an HTTP response from the guest listener means the request reached the WebDAV layer. Opening a port on the hypervisor does not repair the guest channel.
