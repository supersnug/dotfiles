# nl-link-set

Changes kernel link attributes, including administrative state, MTU and name. Inspect the available selectors and properties with:

```sh
nl-link-set --help
```

`--name` selects an existing link; `--rename` supplies its new name. Record the name, index and current value from `nl-link-list --name="$dev" --details`. Confirm that only this link is in scope and that the session can recover if the change interrupts it. After the authorized change find the link again by index and compare the requested attribute. Check the owning network profile if the value must survive reconnection.
