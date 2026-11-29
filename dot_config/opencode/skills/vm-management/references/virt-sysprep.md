# virt-sysprep — prepare a copy to become another machine

Run `virt-sysprep --list-operations` to inspect this build's operation names and defaults. On an offline **clone**, preview a narrow Linux identity reset, for example:

```sh
virt-sysprep --dry-run --operations machine-id,ssh-hostkeys -a "$clone_disk"
```

Verify the guest regenerates the selected identity material on first boot; check fixed addresses, application identities and hostname separately. Repeat the reviewed operation without `--dry-run` only on the intended clone. Do not sysprep the source. `virt-clone` changes host-side identity; this utility changes data inside the disk. See `man virt-sysprep`.
