---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire"]
talent-type: "utility"
talent-level: 1
burn: "—"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-fires-fury
    name: "Fire's Fury"
    tags: [option-type/wild-talent, wild-talent-type/utility, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/fire
        minimum: 1
        as-of: levels
---

# Fire's Fury

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Fire Element|fire]]
- **Type**: utility (Su)
- **Level**: 1
- **Burn**: —

When using fire blasts or composite blasts that include fire, add your [[rangoric-srd/classes/Kineticist#^kineticist-elemental-overflow|elemental overflow]] bonus to the damage dealt. If the kinetic blast normally adds double your elemental overflow bonus to damage, these effects stack.
