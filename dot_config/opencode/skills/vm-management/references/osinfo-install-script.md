# osinfo-install-script — inspect unattended-install support

`osinfo-install-script --list-profiles "$os_id"` lists templates for a particular OS; `--list-config` reports their supported inputs. An OS ID can exist without a suitable unattended profile.

For a supported profile use `--profile="$profile" --output-dir="$private_dir"` with the OS ID and the required configuration from `man osinfo-install-script`. Use a private config file rather than passing passwords on the command line. Review the resulting installer script's disk selection and partitioning before injecting it into media.
