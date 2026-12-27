---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["water"]
talent-type: "substance infusion"
talent-level: 1
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-quenching-infusion
    name: "Quenching Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/water
        minimum: 1
        as-of: levels
---

# Quenching Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Water Element|water]]
- **Type**: substance infusion
- **Level**: 1
- **Burn**: 1
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Charged Water Blast|charged water]], [[rangoric-srd/class-options/wild-talents/Water Blast|water]]
- **Defense**: none

Your blast puts out nonmagical fires as if they had been touched by a water elemental. If you increase the [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] cost to 2 or reduce the damage to 0, it also dispels magical fires as if you were a water elemental with a number of Hit Dice equal to your kineticist level.
