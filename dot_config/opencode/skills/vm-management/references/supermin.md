# supermin — diagnose guestfs appliance construction

`supermin` builds a small appliance from host package inputs. Here libguestfs supplies `/usr/lib/guestfs/supermin.d/packages`, `hostfiles` and compressed archives. On appliance launch failure run `libguestfs-test-tool` first; if its first failure is the supermin build, check for a readable matching kernel/modules and temporary disk space.

`supermin --version` identifies the builder; `man supermin` distinguishes `--prepare` inputs from `--build` output. Do not edit packaged files or remove the appliance cache to fix a guest filesystem inspection error after a successful appliance launch.
