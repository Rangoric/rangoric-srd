---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["earth", "water"]
talent-type: "form infusion"
talent-level: 7
burn: "4"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-fragmentation
    name: "Fragmentation"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/7, unique]
    prerequisites:
      - query: query-kinetic-elements-2
        query-params:
          first: kinetic-element/earth
          second: kinetic-element/water
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-extended-range
        count: 1
        as-of: levels
---

# Fragmentation

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|form infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Earth Element|earth]] or [[rangoric-srd/class-options/elements/Water Element|water]]
- **Type**: form infusion
- **Level**: 7
- **Burn**: 4
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Extended Range|extended range]]
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Earth Blast|earth]], [[rangoric-srd/class-options/wild-talents/Ice Blast|ice]], [[rangoric-srd/class-options/wild-talents/Metal Blast|metal]]
- **Defense**: none or Reflex half; see text

You throw a volatile sphere of solid matter that shatters into countless shards. Attempt a ranged attack roll against a target within 120 feet. If you hit, the target takes your kinetic blast damage, with no attack against its Reflex. All other creatures and objects within a 20-foot burst take half the normal amount of damage, and it attacks their Reflex, a miss halving that damage again. If the attack misses its target, the blast has no effect. The attack bonus is Dexterity-based.
