---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire"]
talent-type: "substance infusion"
talent-level: 4
burn: "3"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-flash-infusion
    name: "Flash Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/4, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/fire
        minimum: 1
        as-of: levels
---

# Flash Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Fire Element|fire]]
- **Type**: substance infusion
- **Level**: 4
- **Burn**: 3
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Blue Flame Blast|blue flame]], [[rangoric-srd/class-options/wild-talents/Fire Blast|fire]], [[rangoric-srd/class-options/wild-talents/Plasma Blast|plasma]]
- **Defense**: Will

Your kinetic blast is so bright that it blinds your foes. Whenever an infused blast hits a foe and penetrates its [[rangoric-srd/rules/Special Abilities and Conditions#Spell Resistance|spell resistance]], the blast also attacks that foe’s Will, and on a hit the foe is [[rangoric-srd/rules/Special Abilities and Conditions#^blinded|blinded]] for 1 round, regardless of whether it takes damage from the blast. You can reduce the blast’s damage by half to increase the attack bonus against Will by 2.
