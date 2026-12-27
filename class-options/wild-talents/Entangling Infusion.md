---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["earth", "water", "wood"]
talent-type: "substance infusion"
talent-level: 2
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-entangling-infusion
    name: "Entangling Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/2, unique]
    prerequisites:
      - query: query-kinetic-elements-3
        query-params:
          first: kinetic-element/earth
          second: kinetic-element/water
          third: kinetic-element/wood
        minimum: 1
        as-of: levels
---

# Entangling Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Earth Element|earth]], [[rangoric-srd/class-options/elements/Water Element|water]], or [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: substance infusion
- **Level**: 2
- **Burn**: 2
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Autumn Blast|autumn]], [[rangoric-srd/class-options/wild-talents/Blizzard Blast|blizzard]], [[rangoric-srd/class-options/wild-talents/Cold Blast|cold]], [[rangoric-srd/class-options/wild-talents/Earth Blast|earth]], [[rangoric-srd/class-options/wild-talents/Ice Blast|ice]], [[rangoric-srd/class-options/wild-talents/Magma Blast|magma]], [[rangoric-srd/class-options/wild-talents/Metal Blast|metal]], [[rangoric-srd/class-options/wild-talents/Mud Blast|mud]], [[rangoric-srd/class-options/wild-talents/Sandstorm Blast|sandstorm]], [[rangoric-srd/class-options/wild-talents/Spring Blast|spring]], [[rangoric-srd/class-options/wild-talents/Summer Blast|summer]], [[rangoric-srd/class-options/wild-talents/Verdant Blast|verdant]], [[rangoric-srd/class-options/wild-talents/Winter Blast|winter]], [[rangoric-srd/class-options/wild-talents/Wood Blast|wood]]
- **Defense**: Reflex

Your kinetic blast surrounds your foes in elemental matter. Whenever a blast with this infusion deals damage to a foe, that foe becomes [[rangoric-srd/rules/Special Abilities and Conditions#^entangled|entangled]] for 1 minute. The foe can remove this condition as a standard action with a successful [[rangoric-srd/skills/Escape Artist|Escape Artist]] or Strength check (with a DC of 10 + your kinetic blast’s attack bonus) or by dealing an amount of damage to the entangling matter equal to double your kineticist level (the matter has hardness 0). If the foe was already entangled by this infusion and a second instance of this infusion hits it, the increased amount of elemental matter fuses to the ground, causing the foe to be rooted in place as though anchored to an immobile object.
