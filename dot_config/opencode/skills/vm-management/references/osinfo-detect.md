# osinfo-detect — identify installer media

Run `osinfo-detect --type=media "$iso"` on the original installer ISO. It compares media signatures with the installed `osinfo-db`; `--all` includes multiple matches. Verify the suggested OS against the intended installer before passing an ID to `virt-install --osinfo`.

An unrecognized derivative or recent ISO is not necessarily corrupt. Compare its distributor-provided checksum, then query the local OS database for a compatible profile. If the CD-ROM device is attached to an overlay, identify the original installer ISO before asking for media detection. See `man osinfo-detect`.
