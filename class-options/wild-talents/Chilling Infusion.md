---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["water"]
talent-type: "substance infusion"
talent-level: 5
burn: "3"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-chilling-infusion
    name: "Chilling Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/5, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/water
        minimum: 1
        as-of: levels
---

# Chilling Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Water Element|water]]
- **Type**: substance infusion
- **Level**: 5
- **Burn**: 3
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Blizzard Blast|blizzard]], [[rangoric-srd/class-options/wild-talents/Cold Blast|cold]], [[rangoric-srd/class-options/wild-talents/Ice Blast|ice]]
- **Defense**: Fortitude

Your kinetic blast chills your foes to the bone, making their movements sluggish. Whenever an infused blast deals cold damage to a foe, that foe is [[rangoric-srd/rules/Special Abilities and Conditions#^staggered|staggered]] for 1 round.
