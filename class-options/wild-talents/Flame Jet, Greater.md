---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire"]
talent-type: "utility"
talent-level: 5
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-flame-jet-greater
    name: "Flame Jet, Greater"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/5, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/fire
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-flame-jet
        count: 1
        as-of: levels
---

# Flame Jet, Greater

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Fire Element|fire]]
- **Type**: utility (Sp)
- **Level**: 5
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Flame Jet|flame jet]]

You can use [[rangoric-srd/class-options/wild-talents/Flame Jet|flame jet]] as a move action and can emanate a mild jet of flame, allowing you to hover without spending an action.
