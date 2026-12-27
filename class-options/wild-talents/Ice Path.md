---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["water"]
talent-type: "utility"
talent-level: 6
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-ice-path
    name: "Ice Path"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/6, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/water
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-icewalker
        count: 1
        as-of: levels
---

# Ice Path

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Water Element|water]]
- **Type**: utility (Su)
- **Level**: 6
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Icewalker|icewalker]]

You freeze water vapor in the air, allowing you to travel above the ground as _[[rangoric-srd/spells/Air Walk|air walk]]_ by walking along the ice, and leaving a path of ice behind you that lasts for 1 round before it melts.
