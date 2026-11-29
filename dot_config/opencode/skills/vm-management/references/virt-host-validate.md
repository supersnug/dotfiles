# virt-host-validate — check whether the host can run QEMU

Run `virt-host-validate qemu` (`libvirt`, `man virt-host-validate`) under the intended user's identity. Match each PASS/WARN/FAIL to the requested workload rather than treating every warning as fatal.

For hardware virtualization failures, check `lscpu`, `stat /dev/kvm` and `id` under the identity reporting the error. An unprivileged devices-cgroup warning alone does not rule out ordinary system KVM guests. An IOMMU warning matters for device assignment, not routine virtual disks.

Next run `/usr/bin/pkexec --disable-internal-agent /usr/bin/virsh -c qemu:///system domcapabilities --virttype kvm --arch x86_64`. Libvirt rejects this query on a `-r` connection. If it succeeds but one VM fails, compare its machine, firmware and emulator with those capabilities and read the QEMU driver journal. Repeating host validation does not test per-domain disk permissions, firmware or available pool space.
