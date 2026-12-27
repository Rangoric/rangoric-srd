---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["water"]
talent-type: "utility"
talent-level: 3
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-water-manipulator
    name: "Water Manipulator"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/3, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/water
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-kinetic-cover
        count: 1
        as-of: levels
---

# Water Manipulator

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Water Element|water]]
- **Type**: utility (Sp)
- **Level**: 3
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Kinetic Cover|kinetic cover]]
- **Defense**: none; see text
- **Spell Resistance**: no

You can manipulate massive quantities of water. As a standard action, you can raise or lower the level of water as if using _[[rangoric-srd/spells/Control Water|control water]]_, or move an amount of water equal to 1/1,000th the amount controlled by that spell to a different location in range. The water remains where you placed it for as long as you remain motionless and take a standard action each round to concentrate on this effect. This wild talent causes a slow effect on creatures made of water, just like control water (vs Will). When you cease concentrating, the water flows normally unless you accept 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] to extend the duration and hold the water in its current position for 10 minutes per kineticist level you possess.
