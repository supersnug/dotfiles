# virt-ssh-helper — identify a remote libvirt socket proxy

This libvirt helper runs on the **hypervisor side** of an SSH management connection. It opens the requested local libvirt URI for the remote client. It does not log in to the guest. Use `pacman -Qo /usr/bin/virt-ssh-helper` and `man virt-ssh-helper` to identify the installed implementation.

If ordinary SSH authentication to the hypervisor succeeded but libvirt reports a socket error, check the requested system versus session URI and whether the authenticated identity is authorized for that socket. For local inspection on this host use the [system libvirt authentication flow](../authentication.md). Starting the helper by hand or changing socket permissions is not a test of the original client's access.
