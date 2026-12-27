---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["water"]
talent-type: "utility"
talent-level: 5
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-shimmering-mirage
    name: "Shimmering Mirage"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/5, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/water
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-shroud-of-water
        count: 1
        as-of: levels
---

# Shimmering Mirage

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Water Element|water]]
- **Type**: utility (Sp)
- **Level**: 5
- **Burn**: 1
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Shroud of Water|shroud of water]]

Your shroud bends light, creating a shimmering mirage. While your [[rangoric-srd/class-options/wild-talents/Shroud of Water|shroud of water]] is active, attacks against you suffer a 20% miss chance due to concealment until the next time your [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] is removed.
