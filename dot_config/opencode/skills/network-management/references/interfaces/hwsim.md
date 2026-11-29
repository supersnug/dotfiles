# hwsim — list simulated wireless radios

Use `hwsim --list` when working with an existing `mac80211_hwsim` test environment. `hwsim --list "$id"` selects a simulated radio by its returned ID. Compare that result with `iw dev` to distinguish the simulated radio from a physical adapter. An absent simulator or unavailable kernel interface is not evidence that the physical Wi-Fi device is missing.

`--create` and `--destroy` change simulated radio inventory. Neither is needed to inspect an existing radio or join Wi-Fi on the host. See `hwsim --help` for the installed build.
