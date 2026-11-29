# dnssec-keyfromlabel — bind an existing HSM key to a zone

Use this when the key object already exists in a configured hardware security module. Establish its label, public algorithm, intended zone/role, and compatibility of the installed BIND/OpenSSL engine before writing local references. `dnssec-keyfromlabel -h` and `named -V` are offline starting points; they do not establish token access.

For supported engine-backed provisioning in a **new staging key directory**, an example shape is:

```sh
dnssec-keyfromlabel -K "$staging_keys" -E "$engine" -l "$key_label" \
  -a ECDSAP256SHA256 -f KSK example.test.
```

Match the algorithm and flags to the real key. The resulting `.key` is public; the `.private` descriptor points signing software at the hardware-held secret. Protect the descriptor; keep token PINs out of labels, shell arguments and reports. Compare the public DNSKEY (and derived DS for a KSK) with the intended object. A readable `.key` does not prove the service account can sign with the HSM; verify an approved staged signing operation and its signatures before deployment. See `man dnssec-keyfromlabel`.
