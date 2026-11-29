# ip6tables-translate — convert one IPv6 rule

`ip6tables-translate -A INPUT -p tcp --dport 443 -j ACCEPT` prints native syntax for the `ip6` family. It is a local text conversion with no kernel commit. Use it when comparing the IPv6 half of a dual-stack migration; do not infer that moving an IPv6 rule into an `inet` chain preserves its original family restriction.

Inspect any address-family checks, protocol expressions, extension matches and verdict. Missing translation is a review item, not an instruction to drop the original constraint. Validate chain reachability, default policy and IPv6 functionality with the complete candidate before a separately approved rollout.

Local reference: `man ip6tables-translate`.
