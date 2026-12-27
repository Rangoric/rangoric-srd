---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire"]
talent-type: "substance infusion"
talent-level: 1
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-burning-infusion
    name: "Burning Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/fire
        minimum: 1
        as-of: levels
---

# Burning Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Fire Element|fire]]
- **Type**: substance infusion
- **Level**: 1
- **Burn**: 1
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Blue Flame Blast|blue flame]], [[rangoric-srd/class-options/wild-talents/Fire Blast|fire]], [[rangoric-srd/class-options/wild-talents/Magma Blast|magma]], [[rangoric-srd/class-options/wild-talents/Plasma Blast|plasma]]
- **Defense**: Reflex

Your kinetic blast ignites your foes. Whenever an infused blast hits a foe and penetrates its [[rangoric-srd/rules/Special Abilities and Conditions#Spell Resistance|spell resistance]], that foe catches on fire, regardless of whether it takes damage. A foe that catches fire takes 1d6 points of fire damage each round until the fire is extinguished. Against a creature on fire from this infusion, any fire kinetic blasts gain a +2 bonus on attack rolls, to DCs, and on caster level checks to overcome spell resistance.
