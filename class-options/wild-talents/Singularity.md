---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["void"]
talent-type: "form infusion"
talent-level: 4
burn: "3"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-singularity
    name: "Singularity"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/4, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/void
        minimum: 1
        as-of: levels
---

# Singularity

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|form infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Void Element|void]]
- **Type**: form infusion
- **Level**: 4
- **Burn**: 3
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Gravity Blast|gravity]], [[rangoric-srd/class-options/wild-talents/Negative Blast|negative]], [[rangoric-srd/class-options/wild-talents/Void Blast|void]]
- **Defense**: Reflex half

You create a growing singularity. Choose a grid intersection within 30 feet. All creatures and objects in a 5-foot-radius burst centered on the intersection take 1/4 your blast’s normal amount of damage (or half damage for a negative blast). On your next turn, the singularity deals damage in a 10-foot-radius burst, and on your turn after that, it deals damage in a 15-foot-radius burst. The DC is Dexterity-based.
