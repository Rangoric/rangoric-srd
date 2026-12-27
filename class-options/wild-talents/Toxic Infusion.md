---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "substance infusion"
talent-level: 4
burn: "3"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-toxic-infusion
    name: "Toxic Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/4, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/wood
        minimum: 1
        as-of: levels
---

# Toxic Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: substance infusion
- **Level**: 4
- **Burn**: 3
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Autumn Blast|autumn]], [[rangoric-srd/class-options/wild-talents/Spring Blast|spring]], [[rangoric-srd/class-options/wild-talents/Summer Blast|summer]], [[rangoric-srd/class-options/wild-talents/Verdant Blast|verdant]], [[rangoric-srd/class-options/wild-talents/Winter Blast|winter]], [[rangoric-srd/class-options/wild-talents/Wood Blast|wood]]
- **Defense**: Fortitude

The plants in your blast are mildly toxic. All creatures that take piercing or slashing damage from your blast are [[rangoric-srd/rules/Special Abilities and Conditions#^sickened|sickened]] for 1 round.
