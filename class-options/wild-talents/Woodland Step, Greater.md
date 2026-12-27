---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "utility"
talent-level: 5
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-woodland-step-greater
    name: "Woodland Step, Greater"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/5, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/wood
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-woodland-step
        count: 1
        as-of: levels
---

# Woodland Step, Greater

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: utility (Sp)
- **Level**: 5
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Woodland Step|woodland step]]

The plants actively assist you and nearby allies. You and all allies within 30 feet benefit as per _[[rangoric-srd/spells/Forest Friend|forest friend]]_.
