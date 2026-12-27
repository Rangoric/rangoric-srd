---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "substance infusion"
talent-level: 7
burn: "4"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-toxic-infusion-greater
    name: "Toxic Infusion, Greater"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/7, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/wood
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-toxic-infusion
        count: 1
        as-of: levels
---

# Toxic Infusion, Greater

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: substance infusion
- **Level**: 7
- **Burn**: 4
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Toxic Infusion|toxic infusion]]
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Autumn Blast|autumn]], [[rangoric-srd/class-options/wild-talents/Spring Blast|spring]], [[rangoric-srd/class-options/wild-talents/Summer Blast|summer]], [[rangoric-srd/class-options/wild-talents/Verdant Blast|verdant]], [[rangoric-srd/class-options/wild-talents/Winter Blast|winter]], [[rangoric-srd/class-options/wild-talents/Wood Blast|wood]]
- **Defense**: Fortitude

Your plant toxin is more virulent. Each time you use this infusion, choose a physical ability score. Creatures that take piercing or slashing damage from your blast are exposed to your [[rangoric-srd/rules/Afflictions#Poison|poison]].

_Blast_—injury; _attack_ vs Fortitude; _frequency_ 1/round for 6 rounds; _effect_ 1d2 damage to the chosen ability score; _cure_ 2 consecutive misses.
