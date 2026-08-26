# `subagents.custom.xml` Format

This is the authoritative format for the optional project file
`docs/subagents.custom.xml`. The shipped source template is
`subagents.custom.TEMPLATE.xml`.

The document is XML 1.0, UTF-8, with exactly one root:

```xml
<subagents-custom version="1">
  <metadata owner="user" />
  <settings />
</subagents-custom>
```

`metadata` is optional and follows the ownership rules in
`subagents.config.xml.FORMAT.md`. `settings` is required. Unknown elements and
attributes are invalid.

## Definitions

Each child `<setting>` has a unique kebab-case `name` and these required
children:

```xml
<setting name="require-release-notes">
  <description>Require release-note evidence.</description>
  <type>boolean</type>
  <default>false</default>
  <scope>orchestrator</scope>
  <safety>safe</safety>
  <requirements>
    <require section="advanced" name="ValidateBeforeRun" equals="true" />
  </requirements>
</setting>
```

`type` is `boolean`, `integer`, `duration`, `size`, `enum`, `string`, `path`,
or `list`. `scope` is `orchestrator`, `worker`, `ledger`, or `all`.
`safety` is `safe`, `caution`, or `dangerous`. Enum definitions contain one or
more `<choice>` elements. List definitions contain repeated `<item>` elements.

Requirements are conjunctive and may reference built-in settings with
`section` and `name`, or another custom setting with `custom`. Custom
requirements must be acyclic and may not enable, weaken, or bypass any
experimental gate. A custom setting cannot override a built-in setting name.

The custom document is required whenever the main config contains a custom
reference. An absent custom document is valid only when the main config's
`custom` section is empty.
