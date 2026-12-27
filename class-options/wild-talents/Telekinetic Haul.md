---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["aether"]
talent-type: "utility"
talent-level: 2
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-telekinetic-haul
    name: "Telekinetic Haul"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/2, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/aether
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-basic-telekinesis
        count: 1
        as-of: levels
---

# Telekinetic Haul

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Aether Element|aether]]
- **Type**: utility (Sp)
- **Level**: 2
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Basic Telekinesis|basic telekinesis]]

When using [[rangoric-srd/class-options/wild-talents/Basic Telekinesis|basic telekinesis]], you can move an object that weighs up to 100 pounds per kineticist level you possess. When using your [[rangoric-srd/class-options/wild-talents/Telekinetic Blast|telekinetic blast]], you can throw an object weighing up to 100 pounds per kineticist level you possess, but this doesn’t increase the damage. If you accept 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]], the maximum weight increases to 1,000 pounds per kineticist level you possess and the duration increases to 1 minute per kineticist level you possess.
