# nm-initrd-generator — interpret early-boot networking

This documented package helper is at `/usr/lib/nm-initrd-generator`, not on the normal command path. It translates network arguments on the **kernel command line** into profiles for an initramfs NetworkManager instance. Use it when a network-root or early remote mount fails before the normal host manager starts.

Preview a proposed interface-specific DHCP argument without installing it: `/usr/lib/nm-initrd-generator --stdout -- "ip=$ifname:dhcp"`. The generated connection should refer to the expected interface and IP method. Confirm that the actual initramfs uses NetworkManager before attributing boot behavior to this helper. Profile generation cannot verify hardware discovery, carrier, lease acquisition or storage availability. See `man nm-initrd-generator`; never pass a diagnostic invocation the live profile directories as output targets.
