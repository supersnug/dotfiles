# vde_plug — identify a switch endpoint

`vde_plug` adapts a VDE switch port to framed Ethernet on standard input/output. Those streams are a data path, not management text. Unlike a TAP attachment, it need not create a kernel interface.

To identify an existing endpoint, use `ps -C vde_plug -o pid,ppid,user,comm`, determine the parent service and switch directory from its launch definition, then match the switch's `port/print` endpoint. The switch can allocate ports dynamically, so a saved port number alone is not an enduring identifier. Do not consume the process streams as diagnostic output. Package reference: `man 1 vde_plug`.
