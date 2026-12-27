---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air"]
talent-type: "utility"
talent-level: 3
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-engulfing-winds
    name: "Engulfing Winds"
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

# Engulfing Winds

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: utility (Sp)
- **Level**: 3
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Enveloping Winds|enveloping winds]]

You bend your winds into a formidable barrier. Until the start of your next turn, you lose the benefits of [[rangoric-srd/class-options/wild-talents/Enveloping Winds|enveloping winds]], but can create a _[[rangoric-srd/spells/Wind Wall|wind wall]]_ as the spell. You can extend the wall’s duration to 1 round per kineticist level by accepting 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]].
