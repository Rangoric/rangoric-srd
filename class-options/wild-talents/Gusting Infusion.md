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
  - id: wild-talent-gusting-infusion
    name: "Gusting Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/air
        minimum: 1
        as-of: levels
---

# Gusting Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: substance infusion
- **Level**: 1
- **Burn**: 1
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Air Blast|air]], [[rangoric-srd/class-options/wild-talents/Blizzard Blast|blizzard]], [[rangoric-srd/class-options/wild-talents/Sandstorm Blast|sandstorm]], [[rangoric-srd/class-options/wild-talents/Thunderstorm Blast|thunderstorm]]
- **Defense**: Fortitude

The wind from your infusion causes your blast to act as an instantaneous _[[rangoric-srd/spells/Gust of Wind|gust of wind]]_. If your blast has a clear path, you can accept 2 additional points of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] or reduce the damage to 0 in order to cause the gust of wind effect to persist for 1 round along that path.
