---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["void"]
talent-type: "substance infusion"
talent-level: 6
burn: "4"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-darkness-infusion-greater
    name: "Darkness Infusion, Greater"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/6, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/void
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-darkness-infusion
        count: 1
        as-of: levels
---

# Darkness Infusion, Greater

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Void Element|void]]
- **Type**: substance infusion
- **Level**: 6
- **Burn**: 4
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Darkness Infusion|darkness infusion]]
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Gravity Blast|gravity]], [[rangoric-srd/class-options/wild-talents/Negative Blast|negative]], [[rangoric-srd/class-options/wild-talents/Void Blast|void]]
- **Defense**: none

Your blast creates supernatural darkness, as per [[rangoric-srd/class-options/wild-talents/Darkness Infusion|darkness infusion]], except it acts as _[[rangoric-srd/spells/Deeper Darkness|deeper darkness]]_ and counts as a 6th-level darkness spell.
