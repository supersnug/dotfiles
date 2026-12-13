# virt-qemu-sev-validate — verify an AMD SEV or SEV-ES launch measurement

Run on a **guest-owner-trusted verifier**, independent of the hypervisor being attested. For an offline SEV disk boot, supply the expected firmware and launch policy, session key file, and reported measurement and platform version for this particular launch:

```sh
virt-qemu-sev-validate --firmware "$firmware" --tk "$session_key_file" \
  --measurement "$measurement" --api-major "$api_major" --api-minor "$api_minor" \
  --build-id "$build_id" --policy "$policy"
```

Direct kernel boot requires the expected kernel, initrd and command line as applicable. SEV-ES also depends on initial CPU state and vCPU count. Do not copy key contents into a command or report. Exit 0 means the launch measurement matched the supplied inputs; exit 1 is a mismatch, whereas other failures can indicate an unsupported scenario, untrusted setup or guest state. Do not accept a result forced with `--insecure` on the hypervisor as independent attestation. This tool is for SEV/SEV-ES, not SNP attestation reports. See `man virt-qemu-sev-validate`.
