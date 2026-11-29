# nmtui-hostname — request a host name change

`nmtui-hostname` starts `nmtui hostname`. Use it in the user's terminal for an intended machine-wide identity change. Read `hostnamectl status` first: a transient name, static name and pretty name are not interchangeable. If the goal is to rename a NetworkManager profile, edit `connection.id` instead.

Record the original static name and whether it was set. After confirmation check `hostnamectl --static` and `nmcli general hostname`. Changing local host identity does not update external DNS records, DHCP reservations, service certificates or existing sessions; verify any dependent service separately. See `man nmtui` and `man hostnamectl`.
