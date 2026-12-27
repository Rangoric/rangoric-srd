---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "utility"
talent-level: 3
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-thorn-flesh
    name: "Thorn Flesh"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/3, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/wood
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-flesh-of-wood
        count: 1
        as-of: levels
---

# Thorn Flesh

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: utility (Sp)
- **Level**: 3
- **Burn**: 1
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Flesh of Wood|flesh of wood]]

You cover your body in barbed thorns that injure foes who strike you. This functions as the [[rangoric-srd/class-options/wild-talents/Jagged Flesh|jagged flesh]] wild talent.
