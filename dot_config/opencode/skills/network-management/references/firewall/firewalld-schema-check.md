# check.sh — validate firewalld object XML

The package helper `/usr/lib/firewalld/xmlschema/check.sh -d LOCAL_DIR` runs `/usr/bin/xmllint` against the shipped schemas for helpers, ICMP types, IP sets, policies, services and zones. Run as an ordinary user on a readable staged directory containing the plural subdirectories (`policies/`, `zones/`, etc.). Each file is checked against the schema for its subdirectory.

Missing subdirectories are skipped; no matching XML anywhere is a failure. A schema failure identifies a file and XML structure to fix. Success does not validate references between objects, firewalld runtime state or policy effects. Follow up with the appropriate client's `--check-config`.

Local source: `/usr/lib/firewalld/xmlschema/check.sh` and adjacent `.xsd` files.
