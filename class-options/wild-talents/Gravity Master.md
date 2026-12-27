---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["void"]
talent-type: "utility"
talent-level: 9
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-gravity-master
    name: "Gravity Master"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/9, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/void
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-gravity-control
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-gravity-control-greater
        count: 1
        as-of: levels
---

# Gravity Master

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Void Element|void]]
- **Type**: utility (Sp)
- **Level**: 9
- **Burn**: 0
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Gravity Control|gravity control]], [[rangoric-srd/class-options/wild-talents/Gravity Control, Greater|greater gravity control]]

You can create areas of altered gravity. This functions as _[[rangoric-srd/spells/Reverse Gravity|reverse gravity]]_, but you can choose for the gravity in the area to pull toward any direction (not just up). If you use this wild talent, any previous use of this wild talent expires immediately.
