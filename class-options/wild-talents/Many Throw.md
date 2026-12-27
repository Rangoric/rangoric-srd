---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["aether"]
talent-type: "form infusion"
talent-level: 8
burn: "4"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-many-throw
    name: "Many Throw"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/8, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/aether
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-extended-range
        count: 1
        as-of: levels
---

# Many Throw

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|form infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Aether Element|aether]]
- **Type**: form infusion
- **Level**: 8
- **Burn**: 4
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Extended Range|extended range]]
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Telekinetic Blast|telekinesis]]
- **Defense**: none

You grab a large number of objects and throw them all at once. You can use your [[rangoric-srd/class-options/wild-talents/Telekinetic Blast|telekinetic blast]] to make attack rolls against a number of targets equal to your kineticist level within 120 feet, but no two targets can be more than 30 feet apart.
