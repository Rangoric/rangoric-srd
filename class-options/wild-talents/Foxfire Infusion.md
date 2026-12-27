---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire", "wood"]
talent-type: "substance infusion"
talent-level: 3
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-foxfire-infusion
    name: "Foxfire Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/3, unique]
    prerequisites:
      - query: query-kinetic-elements-2
        query-params:
          first: kinetic-element/fire
          second: kinetic-element/wood
        minimum: 1
        as-of: levels
      - query: query-either-card-by-id
        query-params:
          first: wild-talent-foxfire
          second: wild-talent-positive-blast
        minimum: 1
        as-of: levels
---

# Foxfire Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Fire Element|fire]] or [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: substance infusion (Sp)
- **Level**: 3
- **Burn**: 2
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Foxfire|foxfire]] or [[rangoric-srd/class-options/wild-talents/Positive Blast|positive blast]]
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Blue Flame Blast|blue flame]], [[rangoric-srd/class-options/wild-talents/Fire Blast|fire]], [[rangoric-srd/class-options/wild-talents/Positive Blast|positive]]
- **Defense**: Will partial

Your blast leaves behind flickering flames that reveal the target’s location as per _[[rangoric-srd/spells/Faerie Fire|faerie fire]]_ for 1 minute (or until your next turn if the blast misses its Will). This effect occurs even if the foe doesn’t take damage, as long as the attack overcomes [[rangoric-srd/rules/Special Abilities and Conditions#Spell Resistance|spell resistance]] (if any). You can reduce the blast’s damage by half to increase the attack bonus against Will by 2.

A creature can remove the revealing flames early by taking a full action to extinguish them.
