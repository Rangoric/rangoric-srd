---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["earth"]
talent-type: "utility"
talent-level: 7
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-shift-earth-greater
    name: "Shift Earth, Greater"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/7, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/earth
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-kinetic-cover
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-shift-earth
        count: 1
        as-of: levels
---

# Shift Earth, Greater

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Earth Element|earth]]
- **Type**: utility (Sp)
- **Level**: 7
- **Burn**: 0
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Kinetic Cover|kinetic cover]], [[rangoric-srd/class-options/wild-talents/Shift Earth|shift earth]]

You can move greater quantities of earth, as the spell _[[rangoric-srd/spells/Move Earth|move earth]]_.
