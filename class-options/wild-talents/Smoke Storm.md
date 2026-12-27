---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire"]
talent-type: "utility"
talent-level: 3
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-smoke-storm
    name: "Smoke Storm"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/3, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/fire
        minimum: 1
        as-of: levels
---

# Smoke Storm

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Fire Element|fire]]
- **Type**: utility (Sp)
- **Level**: 3
- **Burn**: 0
- **Defense**: Fortitude; see text
- **Spell Resistance**: no

You transform a source of open flame within 120 feet into a cloud of choking smoke, filling a 20-foot-radius spread and affecting vision like a [[rangoric-srd/equipment/gear/Smokestick|smokestick]]. All creatures that begin their turns inside the area become [[rangoric-srd/rules/Special Abilities and Conditions#^sickened|sickened]] as long as they remain in the smoke and for 1d4+1 rounds thereafter (vs Fortitude).
