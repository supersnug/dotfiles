# virt-win-reg — inspect or merge an offline Windows registry

`pacman -Qo /usr/bin/virt-win-reg` identifies `guestfs-tools`, but this Perl frontend also imports `Sys::Guestfs`, `Win::Hivex` and `Win::Hivex::Regedit`. Test the installed bindings with `virt-win-reg --help`; if it fails on `Sys::Guestfs`, check `pacman -Qi libguestfs` for the optional Perl binding. Package ownership alone is not a successful runtime check.

With working dependencies, the read form is `virt-win-reg "$windows_image" 'HKLM\SOFTWARE\Microsoft'`. Use a narrow key to avoid dumping the whole hive. `--merge` writes and requires a backed-up, exclusively offline Windows guest. Verify by exporting the affected key afterwards. `man virt-win-reg` works independently of the optional Perl bindings.
