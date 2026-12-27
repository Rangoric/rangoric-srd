---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air", "earth"]
talent-type: "substance infusion"
talent-level: 3
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-magnetic-infusion
    name: "Magnetic Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/3, unique]
    prerequisites:
      - query: query-kinetic-elements-2
        query-params:
          first: kinetic-element/air
          second: kinetic-element/earth
        minimum: 1
        as-of: levels
---

# Magnetic Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Air Element|air]] or [[rangoric-srd/class-options/elements/Earth Element|earth]]
- **Type**: substance infusion
- **Level**: 3
- **Burn**: 2
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Charged Water Blast|charged water]], [[rangoric-srd/class-options/wild-talents/Electric Blast|electric]], [[rangoric-srd/class-options/wild-talents/Metal Blast|metal]], [[rangoric-srd/class-options/wild-talents/Plasma Blast|plasma]], [[rangoric-srd/class-options/wild-talents/Thunderstorm Blast|thunderstorm]]
- **Defense**: none

Your kinetic blast causes your foes to become mildly magnetic. Whenever an infused blast deals damage to a foe, attacks made with metal weapons (including metal kinetic blasts) against that foe receive a +4 bonus until the end of your next turn, and the foe takes a –4 penalty on Reflex Defense to avoid metallic objects.
