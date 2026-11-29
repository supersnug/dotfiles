# wirefilter — inspect a virtual link's impairment settings

`wirefilter` models delay, loss, bandwidth limits and other impairments on a VDE virtual wire. If only this virtual segment is slow or lossy, inspect the filter before attributing the symptom to a physical NIC or host queuing discipline.

Check `ps -C wirefilter -o pid,ppid,user,comm`. The launcher's optional `-f` rc file specifies initial settings, while its optional `-M` management socket exposes current settings. On the existing verified console, `help`, `showcurrent` and `showinfo` display the model's current state and parameters. Compare the configured direction and state to the affected path; asymmetric impairment is possible. Loading a script, starting another filter, or changing a model alters the test conditions. Local reference: `man 1 wirefilter`.
