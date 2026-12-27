---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air"]
talent-type: "utility"
talent-level: 3
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-aerial-evasion
    name: "Aerial Evasion"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/3, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/air
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-enveloping-winds
        count: 1
        as-of: levels
---

# Aerial Evasion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: utility (Su)
- **Level**: 3
- **Burn**: 1
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Enveloping Winds|enveloping winds]]

You use wind to buffet yourself away from area attacks. Until the next time your [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] is removed, you gain [[rangoric-srd/classes/Rogue#^rogue-evasion|evasion]], as the rogue class feature.
