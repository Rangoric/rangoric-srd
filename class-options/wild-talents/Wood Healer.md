---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "utility"
talent-level: 1
burn: "1; see text"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-wood-healer
    name: "Wood Healer"
    tags: [option-type/wild-talent, wild-talent-type/utility, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/wood
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-positive-blast
        count: 1
        as-of: levels
---

# Wood Healer

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: utility (Sp)
- **Level**: 1
- **Burn**: 1; see text
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Positive Blast|positive blast]]
- **Defense**: none
- **Spell Resistance**: yes

This functions as [[rangoric-srd/class-options/wild-talents/Kinetic Healer|kinetic healer]], but you must base the amount of healing on your [[rangoric-srd/class-options/wild-talents/Positive Blast|positive blast]], not [[rangoric-srd/class-options/wild-talents/Wood Blast|wood blast]].

A phytokineticist with positive blast as her first blast qualifies for the [[rangoric-srd/class-options/archetypes/kineticist/Kinetic Chirurgeon (Archetype)|kinetic chirurgeon]] archetype and gains this utility talent instead of kinetic healer.

This wild talent counts as kinetic healer for prerequisites for selecting other kineticist wild talents.
