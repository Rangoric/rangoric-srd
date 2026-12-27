---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "utility"
talent-level: 1
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-woodland-step
    name: "Woodland Step"
    tags: [option-type/wild-talent, wild-talent-type/utility, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/wood
        minimum: 1
        as-of: levels
---

# Woodland Step

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: utility (Su)
- **Level**: 1
- **Burn**: 0

You gain [[rangoric-srd/classes/Druid#^druid-woodland-stride|woodland stride]], as per the druid ability. Due to your ability to manipulate plants, you can attempt a caster level check (DC = 11 + the spell’s caster level) as a standard action to also ignore magically manipulated plants (but not creatures of the plant type).
