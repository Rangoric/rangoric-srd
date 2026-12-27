---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air"]
talent-type: "utility"
talent-level: 1
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-air-cushion
    name: "Air Cushion"
    tags: [option-type/wild-talent, wild-talent-type/utility, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/air
        minimum: 1
        as-of: levels
    on: No Falling Damage # "constantly under the effects of feather fall"
    type: base
    magnitude: 1
---

# Air Cushion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: utility (Sp)
- **Level**: 1
- **Burn**: 0

You cushion a fall from any height. You are constantly under the effects of _[[rangoric-srd/spells/Feather Fall|feather fall]]_, and you count as one size category larger for the purpose of determining how you are affected by wind.
