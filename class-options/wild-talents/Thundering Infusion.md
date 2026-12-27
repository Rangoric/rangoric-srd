---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air"]
talent-type: "substance infusion"
talent-level: 1
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-thundering-infusion
    name: "Thundering Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/air
        minimum: 1
        as-of: levels
---

# Thundering Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: substance infusion
- **Level**: 1
- **Burn**: 1
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Electric Blast|electric]], [[rangoric-srd/class-options/wild-talents/Thunderstorm Blast|thunderstorm]]
- **Defense**: Fortitude

Your lightning brings with it a peal of thunder. Whenever your infused blast hits a foe and penetrates [[rangoric-srd/rules/Special Abilities and Conditions#Spell Resistance|spell resistance]], that foe becomes [[rangoric-srd/rules/Special Abilities and Conditions#^deafened|deafened]], even if the blast doesn’t deal damage.
