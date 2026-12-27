---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["aether"]
talent-type: "utility"
talent-level: 8
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-telekinetic-globe
    name: "Telekinetic Globe"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/8, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/aether
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-force-barrier
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-force-ward
        count: 1
        as-of: levels
---

# Telekinetic Globe

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Aether Element|aether]]
- **Type**: utility (Sp)
- **Level**: 8
- **Burn**: 0
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Force Barrier|force barrier]], [[rangoric-srd/class-options/wild-talents/Force Ward|force ward]]

You can create a globe of force, as the _[[rangoric-srd/spells/Telekinetic Sphere|telekinetic sphere]]_ spell, that lasts as long as you concentrate as a standard action, and you can move the globe as a move action. You can accept 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] to increase the duration to 1 minute per level and eliminate the need to concentrate to maintain the globe.
