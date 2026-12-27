---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["aether"]
talent-type: "form infusion"
talent-level: 3
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-force-hook
    name: "Force Hook"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/3, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/aether
        minimum: 1
        as-of: levels
---

# Force Hook

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|form infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Aether Element|aether]]
- **Type**: form infusion
- **Level**: 3
- **Burn**: 2
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Force Blast|force]]
- **Defense**: none

Your [[rangoric-srd/class-options/wild-talents/Force Blast|force blast]] hooks onto its target and drags you adjacent to it. This effect functions as _[[rangoric-srd/spells/Force Hook Charge|force hook charge]]_, except with the range and damage of your force blast.
