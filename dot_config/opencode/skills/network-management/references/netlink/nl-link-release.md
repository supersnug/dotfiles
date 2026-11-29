# nl-link-release

Detaches a member interface from its master. To see usage without selecting an interface:

```sh
nl-link-release
```

The single positional argument is the **member**, not the bond. No arguments prints usage and returns nonzero; `--help` is not an option parser here. Confirm the current master with `ip -details link show dev "$member"` and inspect the remaining members before approving detachment. Afterward check the member has lost its master, and that the bond still has the expected active path. A successful detach does not assign a standalone address to the released device.
