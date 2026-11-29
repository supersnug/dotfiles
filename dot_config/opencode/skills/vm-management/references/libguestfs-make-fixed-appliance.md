# libguestfs-make-fixed-appliance — prebuild an appliance

The installed `libguestfs` normally uses `/usr/lib/guestfs/supermin.d`. For deployment where runtime supermin builds are unsuitable, choose a dedicated new host directory and run `libguestfs-make-fixed-appliance "$appliance_dir"`. This builds an appliance, not a general-purpose guest OS image.

Point only a test invocation at it: `LIBGUESTFS_PATH="$appliance_dir" libguestfs-test-tool`. Verify successful launch before distributing the files together; rebuild when its kernel or userspace needs updating. See `man libguestfs-make-fixed-appliance`.
