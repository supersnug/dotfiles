# virt-builder — build a guest from a template

`virt-builder --list` enumerates templates from configured repositories and may access the network. Select an actual template ID and architecture, then build to a new destination: `virt-builder "$template_id" --format qcow2 -o "$new_disk"`. Review repository/signature configuration and credential provisioning first; preserve restrictive permissions on generated credentials.

Inspect with `qemu-img info` and `virt-inspector` before importing via `virt-install --import`. A built disk is not a libvirt domain yet. For disconnected builds inspect `man virt-builder` for cache and source options rather than assuming the default repository is cached.
