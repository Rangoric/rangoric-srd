---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire", "water"]
talent-type: "utility"
talent-level: 1
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-heat-adaptation
    name: "Heat Adaptation"
    tags: [option-type/wild-talent, wild-talent-type/utility, unique]
    prerequisites:
      - query: query-kinetic-elements-2
        query-params:
          first: kinetic-element/fire
          second: kinetic-element/water
        minimum: 1
        as-of: levels
---

# Heat Adaptation

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Fire Element|fire]] or [[rangoric-srd/class-options/elements/Water Element|water]]
- **Type**: utility (Sp)
- **Level**: 1
- **Burn**: 0

You are constantly protected by _[[rangoric-srd/spells/Endure Elements|endure elements]]_ against hot temperatures only. You gain an amount of fire resistance equal to twice your current amount of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]].
