---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["earth"]
talent-type: "utility"
talent-level: 5
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-earth-glide
    name: "Earth Glide"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/5, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/earth
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-earth-climb
        count: 1
        as-of: levels
---

# Earth Glide

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Earth Element|earth]]
- **Type**: utility (Su)
- **Level**: 5
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Earth Climb|earth climb]]

You can glide through earth, as an earth elemental’s earth glide ability, with a burrow speed equal to your base land speed.
