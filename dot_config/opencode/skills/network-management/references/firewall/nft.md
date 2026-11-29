# nft — inspect and administer native nf_tables rules

## Read one packet path

```sh
nft list tables
nft -n -y -a list table inet TABLE
nft -n -a list chain inet TABLE CHAIN
nft list hooks
```

Use the family printed with the table, not always `inet`. `ip` and `ip6` each cover one network protocol; `inet` can see both; `arp`, `bridge` and `netdev` operate at other points. The family plus table, chain and (for individual rules) handle identify the object. `-n` avoids name conversions; `-y` renders priority numerically. A base chain has a type, hook, priority and policy. A regular chain has no hook; follow jumps from a base chain to understand when it runs. At a given hook lower numeric priorities run first. An accept in one base chain does not override a later drop in another; a base-chain policy applies on fall-through. Check all relevant families, not just a table named `filter`.

Use `nft -j list table FAMILY TABLE` for structured output. For a configuration diff, `-s` omits stateful details; `-t` **omits set contents**, so avoid it when deciding whether an address is a member. Counters move only where configured. Compare two readings around a known, authorized application test; zero on a rule is not evidence the packet reached that chain. `nft monitor ruleset` observes future changes until interrupted; take a baseline first.

## Apply a bounded change

1. Identify the owner and persistence source. Tables managed by firewalld, xtables compatibility clients or another service are inspected here but edited through that owner. `systemctl cat nftables.service` shows whether the host uses the packaged loader or an override. Starting it executes its file; it does not snapshot the current rules.
2. For a native, exclusively managed table, capture the **full** `nft list table FAMILY TABLE` output and preserve the existing source including includes. Check that the capture succeeded and contains referenced sets/maps, chains, policies and rules. Keep captures private. A printout may contain changing elements, counters or timeouts; restoring policy is not restoring elapsed state or connections.
3. Prepare a trusted nft command file changing only the intended table. Use `nft -c -f CANDIDATE` to check it against the current kernel without committing. Check includes and file paths as well. A successful check is not proof of application reachability. Example of a **candidate line** for a dedicated regular chain: `add rule inet TABLE CHAIN counter comment "count visits"` counts traversals without supplying a verdict; even this requires ownership and review.
4. Prepare the inverse command or scoped replacement before applying. Keep console access independent of the affected path. Run `nft -f CANDIDATE` once: commands in the ruleset batch commit transactionally; separate shell invocations do not. On failure read the location and kernel error and re-list before retrying. On success re-list the chain with `-a`, inspect rule order, then verify intended and unintended traffic with fresh application connections.
5. Put the verified change in the owning source for boot. The packaged unit loads `/etc/nftables.conf`; a runtime `nft` command does not edit it. An append-only file may duplicate rules if loaded twice. Review the full file and its includes before reloading.

## Restore only what you own

For an added rule, identify its **current** handle from a fresh listing and confirm the exact rule, then `nft delete rule FAMILY TABLE CHAIN handle HANDLE`. Handles can change across reload; a rule number in another tool is not a handle. Revert the source too. For recovery of a whole, exclusively owned table that still exists, a reviewed recovery batch can delete that specific table and recreate it from the verified full table definition in the same file. Check with `-c -f`, then apply with `-f` and verify again. Merely loading a list-derived file into an existing table can append duplicates. Never turn a scoped rollback into `flush ruleset`: that removes other owners' and compatibility rules too. If another writer changed the table since the snapshot, reconcile the changes before restoring.

Local references: `man nft` (ruleset, tables, chains, rules, sets and monitor), `nft --help`, `/usr/lib/systemd/system/nftables.service`, `/usr/share/nftables/`.
