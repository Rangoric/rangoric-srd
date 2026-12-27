---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air"]
talent-type: "utility"
talent-level: 5
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-air-shroud-greater
    name: "Air Shroud, Greater"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/5, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/air
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-air-shroud
        count: 1
        as-of: levels
---

# Air Shroud, Greater

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: utility (Sp)
- **Level**: 5
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Air Shroud|air shroud]]

Your [[rangoric-srd/class-options/wild-talents/Air Shroud|air shroud]] improves, granting you the benefits of _[[rangoric-srd/spells/Life Bubble|life bubble]]_. When you accept [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] to grant the benefit to others, the benefit lasts until the next time your burn is removed.
