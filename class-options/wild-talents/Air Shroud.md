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
  - id: wild-talent-air-shroud
    name: "Air Shroud"
    tags: [option-type/wild-talent, wild-talent-type/utility, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/air
        minimum: 1
        as-of: levels
---

# Air Shroud

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: utility (Sp)
- **Level**: 1
- **Burn**: 0

You are always surrounded by air, as _[[rangoric-srd/spells/Air Bubble|air bubble]]_. As a standard action, you can accept 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] to extend the effect to a number of additional creatures equal to your Constitution modifier for 1 minute per kineticist level you possess.
