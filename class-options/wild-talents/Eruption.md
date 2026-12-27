---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire"]
talent-type: "form infusion"
talent-level: 3
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-eruption
    name: "Eruption"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/3, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/fire
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-extended-range
        count: 1
        as-of: levels
---

# Eruption

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|form infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Fire Element|fire]]
- **Type**: form infusion
- **Level**: 3
- **Burn**: 2
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Extended Range|extended range]]
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Blue Flame Blast|blue flame]], [[rangoric-srd/class-options/wild-talents/Fire Blast|fire]], [[rangoric-srd/class-options/wild-talents/Magma Blast|magma]], [[rangoric-srd/class-options/wild-talents/Steam Blast|steam]]
- **Defense**: Reflex half

Your kinetic blast erupts from the ground in a pillar centered anywhere within 120 feet of you. The pillar affects all creatures and objects in a 10-foot-radius cylinder that extends 40 feet above the ground. An energy blast infused with eruption deals its normal damage to each target, while a physical blast deals half its normal amount of damage. The attack bonus is Dexterity-based.
