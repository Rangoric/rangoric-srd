---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air"]
talent-type: "utility"
talent-level: 6
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-wind-manipulator
    name: "Wind Manipulator"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/6, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/air
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-engulfing-winds
        count: 1
        as-of: levels
---

# Wind Manipulator

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: utility (Sp)
- **Level**: 6
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Engulfing Winds|engulfing winds]]

You can call forth mighty winds in an enormous area. As a standard action, you can alter the wind around you as if using _[[rangoric-srd/spells/Control Winds|control winds]]_, but the change remains only for as long as you continue to take a standard action to concentrate on this effect. If you accept 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]], you can extend the duration to 10 minutes per kineticist level you possess without your needing to concentrate.
