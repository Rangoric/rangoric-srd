---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air"]
talent-type: "utility"
talent-level: 3
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-wings-of-air
    name: "Wings of Air"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/3, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/air
        minimum: 1
        as-of: levels
      - query: query-either-card-by-id
        query-params:
          first: wild-talent-air-cushion
          second: wild-talent-airs-leap
        minimum: 1
        as-of: levels
---

# Wings of Air

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: utility (Sp)
- **Level**: 3
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Air Cushion|air cushion]] or [[rangoric-srd/class-options/wild-talents/Air's Leap|air’s leap]]

The air bends to your will, allowing you to soar to great heights. You are constantly under the effects of _[[rangoric-srd/spells/Fly|fly]]_. If this effect is dispelled, you can call it forth again as a standard action.
